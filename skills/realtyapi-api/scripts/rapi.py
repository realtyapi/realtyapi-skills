#!/usr/bin/env python3
"""Call the RealtyAPI REST API from the command line, with a local cache.

    python3 rapi.py <site> <path> [name=value ...] [options]

    python3 rapi.py redfin /detailsbyurl property_url=https://www.redfin.com/...
    python3 rapi.py zillow /pro/byaddress "propertyaddress=1875 Avondale Cir, Jacksonville, FL 32205" --shape
    python3 rapi.py rightmove /search/bylocation location=Bristol searchType=BUY --out bristol.json
    python3 rapi.py --spent

<site> is the subdomain: zillow, redfin, realtor, homes, rightmove, ... (see the
realtyapi-api skill). The key is read from REALTYAPI_API_KEY.

Every call to the API costs credits, empty and "not found" answers included, so
this script caches successful answers in ~/.cache/realtyapi for 24 hours and
reuses them. Use --fresh to force a new call.

Options:
  --fresh          ignore the cache and call the API
  --max-age H      reuse cached answers up to H hours old (default 24)
  --out FILE       write the JSON answer to FILE instead of stdout
  --shape          print the answer's structure (keys, types, list lengths)
                   instead of the full JSON; use it first on big answers
  --spent          print how many API calls this machine made today and exit

Exit codes: 0 ok, 2 bad usage or missing key, 3 the API answered with an error
(the call was still charged), 4 network or HTTP failure.
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "realtyapi")
LOG_FILE = os.path.join(CACHE_DIR, "calls.log")
USER_AGENT = "realtyapi-skills/2.0"
SITE_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"^/[A-Za-z0-9_./-]*$")
ERROR_PREFIXES = ("400:", "401:", "402:", "403:", "404:", "429:", "500:", "502:", "503:")


def usage(msg=None):
    if msg:
        sys.stderr.write("rapi: " + msg + "\n\n")
    sys.stderr.write(__doc__)
    sys.exit(2)


def api_error(data):
    """RealtyAPI answers most failures with HTTP 200 and an error in the body."""
    if not isinstance(data, dict):
        return None
    msg = data.get("message")
    if isinstance(msg, str) and msg.strip().startswith(ERROR_PREFIXES):
        return msg.strip()
    if str(data.get("status", "")).lower() == "error":
        return str(data.get("message") or data.get("error") or "status: error")
    # Some trend endpoints answer "success" but put an error in every section.
    sections = data.get("sections")
    if isinstance(sections, list) and sections and all(
            isinstance(sec, dict) and sec.get("error") and not sec.get("metrics") for sec in sections):
        return "section error: %s" % sections[0].get("error")
    return None


def shape(value, depth=0, max_depth=6, indent="  "):
    pad = indent * depth
    lines = []
    if isinstance(value, dict):
        if depth >= max_depth:
            return [pad + "{...%d keys}" % len(value)]
        for k, v in value.items():
            if isinstance(v, (dict, list)) and v:
                label = "{%d}" % len(v) if isinstance(v, dict) else "[%d]" % len(v)
                lines.append("%s%s %s" % (pad, k, label))
                lines.extend(shape(v, depth + 1, max_depth, indent))
            else:
                lines.append("%s%s: %s" % (pad, k, preview(v)))
    elif isinstance(value, list):
        if value:
            lines.append(pad + "[0] (first of %d)" % len(value))
            lines.extend(shape(value[0], depth + 1, max_depth, indent))
    else:
        lines.append(pad + preview(value))
    return lines


def preview(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, (dict, list)):
        return "{}" if isinstance(v, dict) else "[]"
    s = str(v).replace("\n", " ")
    return json.dumps(s[:60] + ("..." if len(s) > 60 else ""))


def log_call(site, path, cached, error):
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write("%s\t%s\t%s\t%s\t%s\n" % (
            time.strftime("%Y-%m-%dT%H:%M:%S"), site, path,
            "cache" if cached else "api", "error" if error else "ok"))


def spent_today():
    today = time.strftime("%Y-%m-%d")
    api = cache = errors = 0
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE) as f:
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 5 or not parts[0].startswith(today):
                    continue
                if parts[3] == "api":
                    api += 1
                    errors += parts[4] == "error"
                else:
                    cache += 1
    print("Today: %d API calls (%d answered with an error, still charged), %d served from cache."
          % (api, errors, cache))
    print("Most calls cost 1 credit; some cost more. Your dashboard shows exact usage.")


def main(argv):
    if "--spent" in argv:
        spent_today()
        return 0
    fresh = shape_only = False
    max_age = 24.0
    out = None
    pos = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--fresh":
            fresh = True
        elif a == "--shape":
            shape_only = True
        elif a == "--max-age":
            i += 1
            max_age = float(argv[i])
        elif a == "--out":
            i += 1
            out = argv[i]
        elif a in ("-h", "--help"):
            usage()
        else:
            pos.append(a)
        i += 1
    if len(pos) < 2:
        usage("need a site and a path")
    site = pos[0].strip().lower()
    if site.endswith(".realtyapi.io"):
        site = site[: -len(".realtyapi.io")]
    # The key goes in a header to https://<site>.realtyapi.io, so the site must be a
    # plain subdomain and the path a plain path. Anything else could send the key elsewhere.
    if not SITE_RE.match(site):
        usage("site must be a RealtyAPI subdomain such as zillow or rightmove, got %r" % pos[0])
    path = pos[1] if pos[1].startswith("/") else "/" + pos[1]
    if not PATH_RE.match(path) or "//" in path or ".." in path:
        usage("path must look like /search/bylocation, got %r" % pos[1])
    params = []
    for p in pos[2:]:
        if "=" not in p:
            usage("parameters look like name=value, got %r" % p)
        k, v = p.split("=", 1)
        params.append((k, v))

    url = "https://%s.realtyapi.io%s" % (site, path)
    if params:
        url += "?" + urllib.parse.urlencode(params)
    if urllib.parse.urlsplit(url).hostname != site + ".realtyapi.io":
        usage("refusing to send the key to %r" % urllib.parse.urlsplit(url).hostname)

    key = os.environ.get("REALTYAPI_API_KEY", "").strip()
    if not key:
        usage("REALTYAPI_API_KEY is not set. Get a key at https://www.realtyapi.io "
              "and run: export REALTYAPI_API_KEY=rt_...")

    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_file = os.path.join(CACHE_DIR, hashlib.sha256(url.encode()).hexdigest()[:32] + ".json")
    data = None
    cached = False
    if not fresh and os.path.exists(cache_file):
        age_h = (time.time() - os.path.getmtime(cache_file)) / 3600.0
        if age_h <= max_age:
            with open(cache_file) as f:
                data = json.load(f)
            cached = True
            sys.stderr.write("rapi: cached answer from %.1f hours ago (no credit used). "
                             "Add --fresh for a new call.\n" % age_h)

    if data is None:
        req = urllib.request.Request(url, headers={
            "x-realtyapi-key": key,
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            log_call(site, path, False, True)
            hint = ""
            if e.code == 401:
                hint = " The key is missing or wrong."
            elif e.code == 402:
                hint = (" This API needs a monthly plan or the account is out of credits"
                        " (Zillow, Trulia, StreetEasy, HotPads, Bayut, Dubizzle and"
                        " realestate.com.au need a plan).")
            elif e.code == 429:
                hint = " Too many requests at once. Wait a few seconds and slow down."
            sys.stderr.write("rapi: HTTP %d from %s.%s\n%s\n" % (e.code, site, hint, body[:2000]))
            return 4
        except Exception as e:  # network trouble
            sys.stderr.write("rapi: request failed: %s\n" % e)
            return 4
        try:
            data = json.loads(body)
        except ValueError:
            log_call(site, path, False, True)
            sys.stderr.write("rapi: answer was not JSON:\n%s\n" % body[:2000])
            return 4
        err = api_error(data)
        log_call(site, path, False, err)
        if err is None:
            with open(cache_file, "w") as f:
                json.dump(data, f)

    err = api_error(data)
    text = "\n".join(shape(data)) if shape_only else json.dumps(data, indent=2, ensure_ascii=False)
    if out:
        with open(out, "w") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        sys.stderr.write("rapi: saved to %s\n" % out)
        if shape_only:
            print(text)
    else:
        print(text)
    if err:
        sys.stderr.write("rapi: the API answered with an error (charged as a call): %s\n" % err)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
