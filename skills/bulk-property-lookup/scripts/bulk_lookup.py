#!/usr/bin/env python3
"""Fill a CSV of addresses (or listing URLs) with data from one RealtyAPI endpoint.

    python3 bulk_lookup.py --input leads.csv --column address --out leads_enriched.csv \
        --site realtor --path /details/byaddress --param address \
        --fields "status=detail.status,list_price=detail.list_price,url=detail.href"

Each input row makes one API call through rapi.py (from the realtyapi-api
skill), so the answers are cached and logged. The run is resumable: rows
already in --out are skipped. Start with --dry-run to see how many calls the
file needs, and --limit 3 to test the field paths on a few rows.

--fields maps output columns to dot paths in the answer ("a.b.0.c" reads
list items by index). A path that is not in an answer leaves the cell empty:
never fill it from another source.

Other options:
  --extra "name=value"   fixed parameters for every call (repeatable)
  --delay S              seconds between calls (default 0.5)
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RAPI_CANDIDATES = [
    os.path.join(HERE, "..", "..", "realtyapi-api", "scripts", "rapi.py"),
    os.path.join(HERE, "rapi.py"),
]


def find_rapi():
    for c in RAPI_CANDIDATES:
        if os.path.exists(c):
            return os.path.abspath(c)
    sys.exit("rapi.py not found. Install the realtyapi-api skill next to this one.")


def dig(data, path):
    cur = data
    for part in path.split("."):
        if isinstance(cur, list):
            try:
                cur = cur[int(part)]
            except (ValueError, IndexError):
                return None
        elif isinstance(cur, dict):
            if part not in cur:
                return None
            cur = cur[part]
        else:
            return None
    if isinstance(cur, (dict, list)):
        return json.dumps(cur, ensure_ascii=False)
    return cur


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", required=True)
    p.add_argument("--column", required=True, help="input column holding the address or URL")
    p.add_argument("--out", required=True)
    p.add_argument("--site", required=True)
    p.add_argument("--path", required=True)
    p.add_argument("--param", required=True, help="query parameter that takes the column's value")
    p.add_argument("--fields", required=True, help='"col=dot.path,col2=dot.path"')
    p.add_argument("--extra", action="append", default=[])
    p.add_argument("--delay", type=float, default=0.5)
    p.add_argument("--limit", type=int)
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args(argv)

    fields = []
    for chunk in a.fields.split(","):
        if "=" not in chunk:
            sys.exit("bad --fields entry %r (want col=dot.path)" % chunk)
        name, path = chunk.split("=", 1)
        fields.append((name.strip(), path.strip()))

    with open(a.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        in_cols = reader.fieldnames or []
        rows = list(reader)
    if a.column not in in_cols:
        sys.exit("column %r not in %s" % (a.column, in_cols))

    done = set()
    if os.path.exists(a.out):
        with open(a.out, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                done.add(r.get(a.column, ""))
    todo = [r for r in rows if r.get(a.column, "").strip() and r[a.column] not in done]
    if a.limit:
        todo = todo[: a.limit]

    print("%d rows in file, %d already done, %d to look up = %d API calls (cached answers cost nothing)."
          % (len(rows), len(done), len(todo), len(todo)))
    if a.dry_run or not todo:
        return 0

    rapi = find_rapi()
    out_cols = in_cols + [n for n, _ in fields if n not in in_cols] + ["lookup_status"]
    new_file = not os.path.exists(a.out)
    ok = miss = 0
    with open(a.out, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=out_cols, extrasaction="ignore")
        if new_file:
            w.writeheader()
        for i, row in enumerate(todo, 1):
            cmd = [sys.executable, rapi, a.site, a.path, "%s=%s" % (a.param, row[a.column].strip())] + a.extra
            proc = subprocess.run(cmd, capture_output=True, text=True)
            status = "ok"
            data = None
            if proc.returncode in (0, 3):
                try:
                    data = json.loads(proc.stdout)
                except ValueError:
                    status = "bad answer"
                if proc.returncode == 3:
                    status = "not found or error"
            else:
                status = "failed: " + (proc.stderr.strip().splitlines() or ["?"])[-1][:120]
            out = dict(row)
            for name, path in fields:
                out[name] = dig(data, path) if (data is not None and status == "ok") else ""
            out["lookup_status"] = status
            w.writerow(out)
            f.flush()
            ok += status == "ok"
            miss += status != "ok"
            print("[%d/%d] %s: %s" % (i, len(todo), row[a.column][:60], status))
            if proc.returncode == 4 and "HTTP 402" in proc.stderr:
                print("Stopping: the key needs a plan for this API or is out of credits.")
                break
            time.sleep(a.delay)
    print("Done: %d found, %d not found or failed. Output: %s" % (ok, miss, a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
