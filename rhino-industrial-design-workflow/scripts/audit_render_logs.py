"""Summarize surviving Blender logs, without estimating token use."""
import argparse
import collections
import csv
import json
import re
from pathlib import Path


def audit(root, patterns=None):
    root = root.resolve()
    rows = []
    files = {p for pattern in (patterns or ['*.log']) for p in root.rglob(pattern)
             if p.is_file() and root in p.resolve().parents}
    saved = re.compile(r"""Saved:\s*['"](.+?\.png)['"]""", re.I)
    timing = re.compile(r'Time:\s*(?:(\d+):)?(\d+):(\d+(?:\.\d+)?)\s+\(Saving:')
    for path in sorted(files):
        names, times = [], []
        with path.open('rb') as raw:
            enc = 'utf-16' if raw.read(2) in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig'
        with path.open(encoding=enc, errors='replace') as stream:
            for line in stream:
                found = saved.search(line)
                if found:
                    names.append(found[1].replace('\\', '/').split('/')[-1])
                match = timing.search(line)
                if match:
                    times.append(int(match[1] or 0)*3600 + int(match[2])*60 + float(match[3]))
        if not names:
            continue
        folder = path.parent.relative_to(root)
        if folder.parts[-2:] == ('源文件', 'cache'):
            folder = folder.parent.parent
        stage = folder.as_posix()
        kind = 'animation' if path.name == 'motion.log' else ('draft' if path.name in ['draft.log', 'check.log', 'ren.log'] else 'review_classification')
        rows.append(dict(stage=stage, log=path.relative_to(root).as_posix(), kind=kind,
                         png_events=len(names), reported_seconds=round(sum(times), 3),
                         time_count_matches=len(times)==len(names), names=names))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root', type=Path)
    ap.add_argument('--csv', type=Path)
    ap.add_argument('--glob', action='append', help='Log file pattern, repeatable. Default: *.log')
    args = ap.parse_args()
    if any(Path(p).anchor or '..' in Path(p).parts for p in args.glob or []):
        ap.error('Use relative patterns inside root')
    root = args.root.resolve()
    if not root.is_dir():
        ap.error('root must be a directory')
    rows = audit(root, args.glob)
    if args.csv:
        if args.csv.suffix.lower() != '.csv' or any(args.csv.resolve() == (root / r['log']).resolve() for r in rows):
            ap.error('Choose a separate .csv output')
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        fields = ['stage', 'log', 'kind', 'png_events', 'reported_seconds', 'time_count_matches', 'names']
        with args.csv.open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for row in rows:
                writer.writerow({**row, 'names': json.dumps(row['names'], ensure_ascii=False)})
    summaries = []
    for stage in sorted({r['stage'] for r in rows}):
        local = [r for r in rows if r['stage']==stage and r['kind']!='animation']
        count = collections.Counter(n for r in local for n in r['names'])
        summaries.append(dict(stage=stage, png_events=sum(count.values()), unique_output_names=len(count),
                              repeated_names=sum(max(0,n-1) for n in count.values()),
                              animation_events=sum(r['png_events'] for r in rows if r['stage']==stage and r['kind']=='animation')))
    print(json.dumps({'stages': summaries, 'note': 'Counts are surviving save events. Repeats include legitimate draft/release and corrections. Log kinds require review.'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
