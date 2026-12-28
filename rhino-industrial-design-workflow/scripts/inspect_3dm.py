"""Read-only reachable 3DM inventory. Requires rhino3dm."""
import sys, json, argparse
from collections import Counter
import rhino3dm as r

def inspect(path, details=False):
    f = r.File3dm.Read(str(path))
    if f is None:
        raise ValueError("3DM read failed")
    objects = {str(o.Attributes.Id):o for o in f.Objects}
    defs = {str(d.Id):list(map(str,d.GetObjectIds())) for d in f.InstanceDefinitions}
    members = {x for group in defs.values() for x in group}
    roots = [k for k,o in objects.items() if k not in members and not o.Attributes.IsInstanceDefinitionObject]
    types, checks, issues, rows = Counter(), Counter(), [], []
    def walk(k, parent, chain, active):
        g = objects[k].Geometry
        if isinstance(g,r.InstanceReference):
            d = str(g.ParentIdefId)
            if d in active or not defs.get(d) or not g.Xform.IsValid:
                raise ValueError("unresolved, cyclic or invalid instance "+k)
            for child in defs[d]:
                walk(child,r.Transform.Multiply(parent,g.Xform),chain+[k],active|{d})
            return
        typ = type(g).__name__
        types[typ] += 1
        row = dict(path=chain+[k],type=typ)
        try:
            if not g.IsValid:
                raise ValueError(g.IsValidWithLog[1] or "invalid geometry")
            if isinstance(g,r.Brep):
                checks["solid_brep" if g.IsSolid else "open_brep"] += 1
            if details:
                box = parent.TransformBoundingBox(g.GetBoundingBox())
                if not box.IsValid:
                    raise ValueError("no valid bounds")
                row["world_box_conservative"] = [[p.X,p.Y,p.Z] for p in (box.Min,box.Max)]
        except Exception as error:
            issues.append(dict(path=row["path"],error=str(error)))
        if details:
            rows.append(row)
    for k in roots:
        walk(k,r.Transform.Identity(),[],set())
    result = dict(units=str(f.Settings.ModelUnitSystem),tolerance=f.Settings.ModelAbsoluteTolerance,
                  layers=len(f.Layers),records=len(objects),definitions=len(defs),roots=len(roots),
                  reachable=types,checks=checks,issues=issues)
    if details:
        result["objects"]=rows
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model")
    p.add_argument("--details",action="store_true")
    args=p.parse_args()
    try:
        result=inspect(args.model,args.details)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except Exception as e:
        sys.exit(str(e))
    sys.exit(2 if result["issues"] else 0)
