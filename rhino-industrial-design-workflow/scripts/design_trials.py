"""Small comparison plans and project-local decision records. No CAD execution."""
import argparse
import json
import math
import sys
from pathlib import Path

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def need(data, *fields):
    if not isinstance(data, dict):
        raise ValueError("Expected an object")
    for key in fields:
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("Missing text: " + key)

def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return value

def plan(spec):
    need(spec, "question", "baseline", "compare")
    fixed = spec.get("fixed", {})
    varying = spec["variables"]
    if not isinstance(varying, dict) or not varying or not isinstance(fixed, dict) or fixed.keys() & varying.keys():
        raise ValueError("Use disjoint fixed and independent parameters")
    limit = spec["budget"]
    if type(limit) is not int or limit < 1:
        raise ValueError("Specify a positive integer budget including baseline")
    base, changes, units = {}, {}, {}
    for key, var in varying.items():
        need(var, "unit")
        units[key] = var["unit"]
        x = base[key] = number(var["base"])
        values = var["levels"]
        if not isinstance(values, list):
            raise ValueError("Expected levels array: " + key)
        changes[key] = [v for v in dict.fromkeys(number(v) for v in values) if v != x]
        if not changes[key]:
            raise ValueError("No distinct alternatives: " + key)
        if "bounds" in var:
            low, high = map(number, var["bounds"])
            if not all(low <= v <= high for v in [x] + changes[key]):
                raise ValueError("Outside bounds: " + key)
    rows = []
    def add(delta):
        if len(rows) >= limit:
            raise ValueError("Plan exceeds budget. Narrow levels or pairs; no partial plan emitted.")
        rows.append({"delta":delta, "parameters":{**fixed, **base, **delta}})
    add({})
    for key, values in changes.items():
        for v in values:
            add({key:v})
    seen = set()
    for pair in spec.get("pairs", []):
        if not isinstance(pair, list) or len(pair) != 2 or len(set(pair)) != 2 or not set(pair) <= changes.keys():
            raise ValueError("Expected a pair of different variable names")
        a, b = sorted(pair)
        if (a,b) in seen:
            continue
        seen.add((a,b))
        for x in changes[a]:
            for y in changes[b]:
                add({a:x,b:y})
    return {**spec, "units": units, "trials": rows}

def check(row):
    need(row, "id", "version", "question", "change", "basis", "evidence", "result", "limits")
    if row.get("basis") not in ("proposal","decision","calculation","inspection","test","preference"):
        raise ValueError("Unknown evidence basis")
    if "revises" in row:
        need(row, "revises")

def history(path):
    if path.suffix.lower() != ".jsonl":
        raise ValueError("Use a project .jsonl ledger")
    rows = {}
    if path.exists():
        with path.open(encoding="utf-8-sig") as stream:
            for line in stream:
                if not line.strip():
                    continue
                row = json.loads(line)
                check(row)
                if row["id"] in rows or ("revises" in row and row["revises"] not in rows):
                    raise ValueError("Conflicting record ID or missing earlier record")
                rows[row["id"]] = row
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action",required=True)
    sub.add_parser("plan").add_argument("spec",type=Path)
    add = sub.add_parser("add")
    add.add_argument("record",type=Path)
    find = sub.add_parser("find")
    find.add_argument("term")
    for p in (add,find):
        p.add_argument("--ledger",type=Path,required=True)
    a = parser.parse_args()
    if a.action=="plan":
        return plan(read(a.spec))
    rows = history(a.ledger)
    if a.action=="find":
        if not a.ledger.exists():
            raise ValueError("No ledger at that path")
        matches = {i for i,r in rows.items() if a.term.casefold() in json.dumps(r,ensure_ascii=False).casefold()}
        for i,r in reversed(list(rows.items())):
            if i in matches and r.get("revises"):
                matches.add(r["revises"])
        for i,r in rows.items():
            if r.get("revises") in matches:
                matches.add(i)
        return [r for i,r in rows.items() if i in matches]
    row = read(a.record)
    check(row)
    key = row["id"]
    if key in rows:
        if rows[key] == row:
            return {"unchanged":key}
        raise ValueError("Keep previous entry. Use new id and revises.")
    if "revises" in row and row["revises"] not in rows:
        raise ValueError("Missing earlier record")
    line = json.dumps(row,ensure_ascii=False,allow_nan=False).encode("utf-8")
    with a.ledger.open("a+b") as stream:
        sep = b""
        if stream.tell():
            stream.seek(-1,2)
            if stream.read(1)!=b"\n":
                sep = b"\n"
        stream.write(sep+line+b"\n")
    return {"added":key}

if __name__ == "__main__":
    try:
        print(json.dumps(main(),ensure_ascii=False,indent=2,allow_nan=False))
    except (ValueError, TypeError, KeyError, OverflowError, OSError) as error:
        print(str(error),file=sys.stderr)
        sys.exit(2)
