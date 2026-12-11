#!/usr/bin/env python3
"""Booked-or-blocked share of upcoming nights from saved Airbnb or Vrbo calendars.

Save each calendar first, for example:
  python3 ../realtyapi-api/scripts/rapi.py airbnb /home/availability listingId=123 --out cal/123.json
  python3 ../realtyapi-api/scripts/rapi.py vrbo /availability_byid propertyId=456 \
      startDate=2027-01-01 endDate=2027-03-31 --out cal/456.json

Then:
  python3 scripts/calendar_stats.py cal/*.json [--from 2027-01-01] [--json]

A night that is not available was either booked or blocked by the host. The
calendar can't tell the two apart, so the share is an upper bound on occupancy,
and it is most meaningful for the next 30 to 90 days.
"""
import argparse
import datetime as dt
import json
import os
import statistics
import sys

WINDOWS = (30, 60, 90, 180, 365)


def nights_from_airbnb(body):
    months = body if isinstance(body, list) else body.get("calendarMonths") or body.get("data") or []
    out = {}
    for month in months:
        for day in month.get("days", []):
            try:
                date = dt.date.fromisoformat(day["date"])
            except (KeyError, ValueError):
                continue
            out[date] = bool(day.get("available"))
    return out


def nights_from_vrbo(body):
    out = {}
    days = (body.get("availability") or {}).get("days") or []
    for day in days:
        d = day.get("date") or {}
        try:
            date = dt.date(int(d["year"]), int(d["month"]), int(d["day"]))
        except (KeyError, TypeError, ValueError):
            continue
        out[date] = bool(day.get("available"))
    return out


def load(path):
    with open(path) as f:
        body = json.load(f)
    if isinstance(body, dict) and "availability" in body:
        return "vrbo", nights_from_vrbo(body)
    return "airbnb", nights_from_airbnb(body)


def window_stats(nights, start, days):
    end = start + dt.timedelta(days=days)
    seen = [avail for date, avail in nights.items() if start <= date < end]
    if not seen:
        return None
    closed = sum(1 for avail in seen if not avail)
    return {"nights": len(seen), "unavailable": closed, "share": round(closed / len(seen), 3)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--from", dest="start", help="first night to count, YYYY-MM-DD (default: today)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    start = dt.date.fromisoformat(args.start) if args.start else dt.date.today()

    rows = []
    for path in args.files:
        try:
            site, nights = load(path)
        except (OSError, ValueError) as ex:
            print(f"skip {path}: {ex}", file=sys.stderr)
            continue
        ahead = [d for d in nights if d >= start]
        row = {"file": path, "site": site, "nights_covered": len(ahead),
               "last_night": max(ahead).isoformat() if ahead else None}
        for w in WINDOWS:
            row[f"next_{w}"] = window_stats(nights, start, w)
        rows.append(row)

    summary = {}
    for w in WINDOWS:
        shares = [r[f"next_{w}"]["share"] for r in rows if r[f"next_{w}"] and r[f"next_{w}"]["nights"] >= w * 0.8]
        if shares:
            q = statistics.quantiles(shares, n=4) if len(shares) >= 4 else [min(shares), statistics.median(shares), max(shares)]
            summary[f"next_{w}"] = {"listings": len(shares), "median": round(statistics.median(shares), 3),
                                    "p25": round(q[0], 3), "p75": round(q[-1], 3)}

    if args.json:
        print(json.dumps({"from": start.isoformat(), "listings": rows, "summary": summary}, indent=2))
        return

    shown = [w for w in WINDOWS if f"next_{w}" in summary]
    print(f"Unavailable share of nights from {start} (booked or blocked)")
    header = "listing".ljust(24) + f"{'covered':>12}" + "".join(f"{'next ' + str(w):>11}" for w in shown)
    print(header)
    for r in rows:
        cells = []
        for w in shown:
            s = r[f"next_{w}"]
            cells.append(f"{s['share'] * 100:>10.0f}%" if s and s["nights"] >= w * 0.8 else f"{'-':>11}")
        name = os.path.splitext(os.path.basename(r["file"]))[0][:23]
        covered = f"{r['nights_covered']} nights"
        print(name.ljust(24) + f"{covered:>12}" + "".join(cells))
    print()
    covers = sorted(r["nights_covered"] for r in rows if r["nights_covered"])
    if covers:
        print(f"Calendars reach {covers[0]} to {covers[-1]} nights ahead. A window counts for a listing only when its calendar covers at least 80% of it.")
        if covers[-1] < 100:
            print("Short calendars (Airbnb shows about 3 months) cover one season only; don't annualise them without saying so.")
    for key, s in summary.items():
        print(f"{key}: median {s['median'] * 100:.0f}%, middle half {s['p25'] * 100:.0f}% to {s['p75'] * 100:.0f}% ({s['listings']} listings)")


if __name__ == "__main__":
    main()
