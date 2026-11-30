#!/usr/bin/env python3
"""Find docs URLs that return 404.

Checks every URL Google or readers may still use: the paths in
.github/redirect-guard/known-urls.txt plus every page in the live sitemap.
Prints the broken ones and writes them to the file named by --out.
Every page seen is remembered in --seen, so a page that disappears from the
sitemap later is still checked.
"""
import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.request

SITE = "https://docs.fastn.ai"
KNOWN = ".github/redirect-guard/known-urls.txt"
UA = "fastn-docs-redirect-guard"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def sitemap_paths():
    paths, todo, seen = set(), [SITE + "/sitemap.xml"], set()
    while todo:
        u = todo.pop()
        if u in seen:
            continue
        seen.add(u)
        for loc in re.findall(r"<loc>([^<]+)</loc>", fetch(u)):
            if loc.endswith(".xml"):
                todo.append(loc)
            elif loc.startswith(SITE):
                paths.add(loc[len(SITE):].rstrip("/") or "/")
    return paths


def status(path):
    req = urllib.request.Request(SITE + path, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return path, r.status
    except urllib.error.HTTPError as e:
        return path, e.code
    except Exception as e:  # network trouble is not a 404
        return path, f"error: {e}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="broken.txt")
    ap.add_argument("--seen", default="seen-urls.txt",
                    help="every page seen in past runs; kept between runs by the workflow cache")
    args = ap.parse_args()

    def read(path):
        try:
            return {l.strip() for l in open(path) if l.strip().startswith("/")}
        except FileNotFoundError:
            return set()

    known = read(KNOWN) | read(args.seen)
    live = sitemap_paths()
    paths = sorted(known | live)

    with concurrent.futures.ThreadPoolExecutor(16) as ex:
        results = list(ex.map(status, paths))

    broken = sorted(p for p, s in results if s == 404)
    errors = sorted(f"{p} ({s})" for p, s in results if isinstance(s, str))
    with open(args.out, "w") as f:
        f.write("".join(p + "\n" for p in broken))

    with open(args.seen, "w") as f:
        f.write("".join(p + "\n" for p in paths))

    print(f"checked {len(paths)} URLs: {len(broken)} return 404, {len(errors)} could not be reached")
    for p in broken:
        print("404", SITE + p)
    for e in errors[:20]:
        print("unreachable", e)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
