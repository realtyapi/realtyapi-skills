#!/usr/bin/env python3
"""Compare today's listings with the last saved snapshot of a watched search.

    python3 snapshot_diff.py --state watches/austin-3bd.json --current today.json

--current is a JSON list of listings already normalized to these keys
(only "id" is required; leave out what the site didn't return):

    {"id": "...", "url": "...", "address": "...", "price": 425000,
     "status": "For sale", "beds": 3, "baths": 2, "sqft": 1650}

The first run saves a baseline. Later runs print what changed since the last
run (new listings, price changes, status changes, listings that disappeared)
and then replace the snapshot. Add --dry-run to compare without saving, and
--json for machine-readable output.

A listing missing from one run is not proof that it sold: searches can drop
listings for paging or ranking reasons. Report it as "no longer in the search".
"""
import argparse
import json
import os
import sys
import time

TRACKED = ("price", "status")
OTHER = ("beds", "baths", "sqft", "address", "url")


def load(path, default):
    if not os.path.exists(path):
        return default
    with open(path) as f:
        return json.load(f)


def num(v):
    if isinstance(v, (int, float)):
        return v
    try:
        return float(str(v).replace(",", "").replace("$", "").replace("£", "").replace("€", "").strip())
    except ValueError:
        return None


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--state", required=True, help="snapshot file for this watch")
    p.add_argument("--current", required=True, help="JSON list of today's normalized listings")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    current = load(a.current, None)
    if not isinstance(current, list):
        sys.exit("--current must be a JSON list of listings")
    now = {}
    for item in current:
        if isinstance(item, dict) and item.get("id") not in (None, ""):
            now[str(item["id"])] = item
    state = load(a.state, {})
    before = state.get("listings", {})
    first_run = not state

    new = [now[k] for k in now if k not in before]
    gone = [before[k] for k in before if k not in now]
    changes = []
    for k in now:
        if k not in before:
            continue
        old, cur = before[k], now[k]
        diff = {}
        for field in TRACKED:
            if field in cur and field in old and cur[field] != old[field]:
                diff[field] = {"from": old[field], "to": cur[field]}
        if diff:
            entry = {"id": k, "address": cur.get("address") or old.get("address"), "url": cur.get("url") or old.get("url"), "changes": diff}
            if "price" in diff:
                o, n = num(diff["price"]["from"]), num(diff["price"]["to"])
                if o and n is not None:
                    entry["price_change_pct"] = round((n - o) / o * 100, 2)
            changes.append(entry)

    result = {
        "checked_at": time.strftime("%Y-%m-%d %H:%M"),
        "last_checked_at": state.get("checked_at"),
        "first_run": first_run,
        "counts": {"now": len(now), "before": len(before), "new": 0 if first_run else len(new),
                   "changed": len(changes), "gone": len(gone)},
        "new": [] if first_run else new,
        "changed": changes,
        "gone": gone,
    }

    if not a.dry_run:
        os.makedirs(os.path.dirname(os.path.abspath(a.state)), exist_ok=True)
        with open(a.state, "w") as f:
            json.dump({"checked_at": result["checked_at"], "listings": now}, f, indent=1)

    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    if first_run:
        print("Baseline saved: %d listings. The next run will report changes." % len(now))
        return 0
    print("Since %s: %d new, %d changed, %d no longer in the search (%d listings now)." % (
        state.get("checked_at"), len(new), len(changes), len(gone), len(now)))
    for item in new:
        print("NEW      %s | %s | %s" % (item.get("address", item["id"]), item.get("price", ""), item.get("url", "")))
    for c in changes:
        parts = ["%s %s -> %s" % (k, v["from"], v["to"]) for k, v in c["changes"].items()]
        if "price_change_pct" in c:
            parts.append("(%+.1f%%)" % c["price_change_pct"])
        print("CHANGED  %s | %s | %s" % (c.get("address") or c["id"], "; ".join(parts), c.get("url") or ""))
    for item in gone:
        print("GONE     %s | %s | %s" % (item.get("address", item.get("id")), item.get("price", ""), item.get("url", "")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
