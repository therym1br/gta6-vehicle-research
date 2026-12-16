#!/usr/bin/env python3
"""Search everything in data/ from the command line: names, hashes, copied cars, colours and test results.

    python tools/search.py off_white            words: every one must match (any order, any case)
    python tools/search.py 07446f7b             a code: every name, car and result it appears in
    python tools/search.py --type copy capri    only one kind: name, copy, colour, review
    python tools/search.py --hash some_name     what joaat gives for a name, and whether we know that code

Only the standard library; works on Python 3.8+.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from joaat import joaat  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def main():
    ap = argparse.ArgumentParser(description="Search the findings.")
    ap.add_argument("words", nargs="*")
    ap.add_argument("--type", choices=["name", "copy", "colour", "review"])
    ap.add_argument("--hash", metavar="NAME", help="joaat a name and look its code up")
    ap.add_argument("--limit", type=int, default=40)
    a = ap.parse_args()
    idx = json.load(open(os.path.join(DATA, "search-index.json"), encoding="utf-8"))
    words = [w.lower() for w in a.words]
    if a.hash:
        h = joaat(a.hash)
        print("joaat(%s) = %s" % (a.hash.lower(), h))
        words = [h]
    if not words:
        ap.print_help()
        return
    hits = []
    for r in idx:
        if a.type and r["t"] != a.type:
            continue
        hay = " ".join([r["h"], r["title"], r["sub"], r["text"]]).lower()
        if all(w in hay for w in words):
            hits.append(r)
    for r in hits[: a.limit]:
        print("[%s] %s  %s\n        %s" % (r["t"], r["h"] or "-", r["title"], r["sub"]))
    print("%d found%s" % (len(hits), " (showing %d; --limit to see more)" % a.limit if len(hits) > a.limit else ""))


if __name__ == "__main__":
    main()
