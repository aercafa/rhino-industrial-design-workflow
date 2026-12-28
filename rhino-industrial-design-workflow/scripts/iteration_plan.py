"""Content-based incremental plan. Does not run generators or verify CAD."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def path_hash(path):
    if path.is_file():
        h = hashlib.sha256()
        with path.open('rb') as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b''):
                h.update(chunk)
        return h.hexdigest()
    if path.is_dir():
        values = []
        for item in sorted(path.rglob('*')):
            if item.is_symlink():
                raise ValueError('Directory inputs cannot contain symlinks')
            if item.is_file():
                values.append((item.relative_to(path).as_posix(), path_hash(item)))
        return digest(values)
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=['plan', 'record'])
    ap.add_argument('--spec', type=Path, required=True)
    ap.add_argument('--state', type=Path, required=True)
    ap.add_argument('--mode', choices=['draft', 'release'], default='draft')
    ap.add_argument('--node', action='append', help='Plan only this target and its dependencies (repeatable); record one node')
    args = ap.parse_args()
    root = args.spec.resolve().parent
    spec = json.loads(args.spec.read_text('utf-8-sig'))
    state = json.loads(args.state.read_text('utf-8-sig')) if args.state.exists() else {}
    sources, nodes = spec['inputs'], spec['nodes']
    if set(sources) & set(nodes):
        raise ValueError('Input and node names must be distinct')

    def local(name):
        p = (root / name).resolve()
        if p == root or root not in p.parents:
            raise ValueError('Path must stay inside spec root: ' + name)
        return p

    state_path = args.state.resolve()
    if state_path == args.spec.resolve():
        raise ValueError('State cannot be the spec')
    for name, node in nodes.items():
        if not node.get('outputs'):
            raise ValueError('Node needs outputs: ' + name)
    output_paths = [local(p) for node in nodes.values() for p in node['outputs']]
    output_set = set(output_paths)
    if len(output_paths) != len(output_set):
        raise ValueError('Each output must have one owner')
    def overlaps(p):
        return p in output_set or not output_set.isdisjoint(p.parents)
    if any(not output_set.isdisjoint(p.parents) for p in output_set):
        raise ValueError('Nested outputs must not overlap')
    if overlaps(state_path) or overlaps(args.spec.resolve()):
        raise ValueError('State and spec must be outside outputs')
    forbidden = {state_path, *state_path.parents}
    for out in output_set:
        forbidden.update(out.parents)
    paths = {}
    for key, path in sources.items():
        p = local(path)
        if p in forbidden or overlaps(p):
            raise ValueError('Input conflicts with state or output: ' + path)
        paths[key] = p
    # Validate all paths, read file contents only for requested branches.
    cache = {}
    def fingerprint(p):
        if p not in cache:
            cache[p] = path_hash(p)
        return cache[p]

    evaluated, visiting, order = {}, set(), []

    def evaluate(name):
        if name in evaluated:
            return evaluated[name]
        if name not in nodes:
            raise ValueError('Unknown dependency: ' + name)
        if name in visiting:
            raise ValueError('Dependency cycle at ' + name)
        visiting.add(name)
        node = nodes[name]
        dep_values, dep_dirty = {}, False
        for dep in node.get('deps', []):
            if dep in sources:
                dep_values[dep] = fingerprint(paths[dep])
                if dep_values[dep] is None:
                    raise ValueError('Missing input: ' + sources[dep])
            else:
                row = evaluate(dep)
                dep_values[dep] = [row['signature'], row['output_hashes']]
                dep_dirty |= row['dirty']
        signature = digest({'deps': dep_values, 'recipe': node.get('recipe'), 'outputs': node['outputs']})
        outputs = {p: fingerprint(local(p)) for p in node['outputs']}
        old = state.get(name)
        reason = []
        if not old:
            reason.append('not_recorded')
        elif old['signature'] != signature:
            reason.append('inputs_or_recipe_changed')
        if dep_dirty:
            reason.append('upstream_dirty')
        if any(v is None for v in outputs.values()):
            reason.append('output_missing')
        if old and any(v is not None and old['output_hashes'].get(p) != v for p, v in outputs.items()):
            reason.append('output_changed_review_before_overwrite')
        row = dict(node=name, dirty=bool(reason), reasons=reason, signature=signature, output_hashes=outputs)
        evaluated[name] = row
        visiting.remove(name)
        order.append(name)
        return row

    if args.action == 'record':
        if not args.node or len(args.node) != 1 or args.node[0] not in nodes:
            raise ValueError('record requires a known --node')
        args.node = args.node[0]
        row = evaluate(args.node)
        for dep in nodes[args.node].get('deps', []):
            if dep in nodes and evaluate(dep)['dirty']:
                raise ValueError('Complete and record upstream first: ' + dep)
        if any(v is None for v in row['output_hashes'].values()):
            raise ValueError('Cannot record missing outputs')
        state[args.node] = {k: row[k] for k in ('signature', 'output_hashes')}
        args.state.parent.mkdir(parents=True, exist_ok=True)
        from tempfile import NamedTemporaryFile
        with NamedTemporaryFile('w', encoding='utf-8', dir=args.state.parent, delete=False) as handle:
            json.dump(state, handle, ensure_ascii=False, indent=2)
        Path(handle.name).replace(args.state)
        print(json.dumps({'recorded': args.node, 'note': 'Files recorded; generation and verification are caller responsibilities'}))
    else:
        targets = args.node or [n for n, v in nodes.items() if args.mode in v.get('modes', ['draft', 'release'])]
        for name in targets:
            if name not in nodes:
                raise ValueError('Unknown target: ' + name)
            if args.mode not in nodes[name].get('modes', ['draft', 'release']):
                raise ValueError('Target not enabled for ' + args.mode + ': ' + name)
            evaluate(name)
        print(json.dumps({'mode': args.mode, 'order': [evaluated[n] for n in order]}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(2)
