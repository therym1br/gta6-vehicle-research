#!/usr/bin/env python3
"""Rebuilds data/search-index.json (what the search page and tools/search.py read) from the other data files.
Run it after changing anything in data/:   python tools/build_index.py
"""
import csv
import json
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    idx = []
    with open(os.path.join(DATA, "names.tsv"), encoding="utf-8", newline="") as fh:
        names = sorted(csv.DictReader(fh, delimiter="\t"), key=lambda r: (r["kind"], r["name"]))
    for r in names:
        idx.append({"t": "name", "h": r["hash"], "title": r["name"], "sub": r["kind"] + " - " + r["source"], "text": r["evidence"]})
    for c in load("street-copies.json")["copies"]:
        idx.append({"t": "copy", "h": c["kit"], "title": c["name"],
                    "sub": "%s - %s (%s), %d parts" % (c["department"], c["vehicle"], c["model"] or "?", len(c["parts"])),
                    "text": " ".join([c["model_hash"], c["note"] or ""] + ["%s:%s %s %s" % (p["slot"], p["item"], p["slot_name"] or "", p["item_name"] or "") for p in c["parts"]]),
                    "id": c["id"]})
    for c in load("paint.json")["colours"]:
        idx.append({"t": "colour", "h": c["layers"]["1"], "title": c["colour"].replace("_", " "), "sub": "paint colour, layers 1-4",
                    "text": " ".join(c["layers"].values()) + " " + (c["note"] or "") + " " + " ".join(c["seen_on_copied_cars"])})
    for r in load("police-presets-in-sixm.json")["results"]:
        idx.append({"t": "review", "h": r["preset"] or "", "title": "%s: %s" % (r["department"], r["label"]),
                    "sub": "%s - said %s - %s" % (r["tested_as"], r["verdict"], r["status"]),
                    "text": " ".join(x for x in [r["vehicle"], r["model_hash"] or "", r["notes"] or ""] if x)})
    with open(os.path.join(DATA, "search-index.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(idx, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")
    print("search-index.json: %d records" % len(idx))


if __name__ == "__main__":
    main()
