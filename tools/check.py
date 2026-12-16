#!/usr/bin/env python3
"""Checks the data before anything is merged (run by GitHub Actions on every push and pull request).

  * every name in data/names.tsv hashes to its code (joaat), and no code or name appears twice;
  * every colour's layer codes are joaat of cmn_paint<layer>_colour_<colour>; slot codes match their names;
  * every part on a copied car is two 8-digit codes, and any name given for one is right;
  * every JSON file parses and carries the licence; the search index covers every record;
  * in README.md and findings/, every `name` written next to its `code` hashes to it.

    python tools/check.py      (exit code 1 if anything is wrong)
"""
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from joaat import joaat  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
errors = []


def bad(msg):
    errors.append(msg)


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as fh:
        d = json.load(fh)
    if isinstance(d, dict) and d.get("license") != "MIT":
        bad("%s: no MIT licence field" % name)
    return d


H8 = re.compile(r"^[0-9a-f]{8}$")

# names
names, seen_names = {}, set()
with open(os.path.join(DATA, "names.tsv"), encoding="utf-8", newline="") as fh:
    for i, r in enumerate(csv.DictReader(fh, delimiter="\t"), 2):
        h, n = r["hash"], r["name"]
        if not H8.match(h):
            bad("names.tsv line %d: %r is not an 8-digit lower-case hex code" % (i, h))
        if joaat(n) != h:
            bad("names.tsv line %d: joaat(%s) is %s, not %s" % (i, n, joaat(n), h))
        if h in names:
            bad("names.tsv line %d: code %s appears twice" % (i, h))
        if n in seen_names:
            bad("names.tsv line %d: name %s appears twice" % (i, n))
        if r["kind"] not in ("item", "slot"):
            bad("names.tsv line %d: kind must be item or slot" % i)
        if not r["source"] or not r["evidence"]:
            bad("names.tsv line %d: a source and evidence are needed" % i)
        names[h] = n
        seen_names.add(n)

# paint
paint = load("paint.json")
for slot, h in paint["slots"].items():
    if joaat(slot) != h:
        bad("paint.json slot %s: joaat is %s, not %s" % (slot, joaat(slot), h))
for c in paint["colours"]:
    for layer, h in c["layers"].items():
        want = joaat("cmn_paint%s_colour_%s" % (layer, c["colour"]))
        if want != h:
            bad("paint.json %s layer %s: %s, should be %s" % (c["colour"], layer, h, want))

# condition
cond = load("condition.json")
for group in ("wear_slots", "clean_items"):
    for n, h in cond[group].items():
        if joaat(n) != h:
            bad("condition.json %s: joaat(%s) is not %s" % (group, n, h))
for m, conds in cond["conditions_by_model"].items():
    for k, h in conds.items():
        if joaat("%s_%s" % (m, k)) != h:
            bad("condition.json: joaat(%s_%s) is not %s" % (m, k, h))

# copies
copies = load("street-copies.json")["copies"]
ids = set()
for c in copies:
    if c["id"] in ids:
        bad("street-copies.json: id %s twice" % c["id"])
    ids.add(c["id"])
    for p in c["parts"]:
        for k in ("slot", "item"):
            if not H8.match(p[k]):
                bad("copy %s: %s %r is not an 8-digit code" % (c["id"], k, p[k]))
            n = p.get(k + "_name")
            if n and joaat(n) != p[k]:
                bad("copy %s: %s_name %s doesn't hash to %s" % (c["id"], k, n, p[k]))

# review
rev = load("police-presets-in-sixm.json")["results"]
for i, r in enumerate(rev):
    if r["verdict"] not in ("yes", "no", "broken"):
        bad("police-presets-in-sixm.json row %d: verdict must be yes, no or broken" % i)
    if r["preset"] and not H8.match(r["preset"]):
        bad("police-presets-in-sixm.json row %d: preset %r" % (i, r["preset"]))
load("departments.json")

# search index
idx = load("search-index.json")
count = {}
for r in idx:
    count[r["t"]] = count.get(r["t"], 0) + 1
want = {"name": len(names), "copy": len(copies), "colour": len(paint["colours"]), "review": len(rev)}
for k, v in want.items():
    if count.get(k) != v:
        bad("search-index.json has %s %s records, the data has %s: run the index builder again" % (count.get(k), k, v))

# the write-ups: a `name` written next to a `code` must hash to it (catches typos in the docs)
ROOT = os.path.join(DATA, "..")
pair = re.compile(r"`([a-z][a-z0-9_]*[a-z0-9])`\s*(?:\|\s*)?`([0-9a-f]{8})`")
docs = [os.path.join(ROOT, "README.md")] + [os.path.join(ROOT, "findings", f) for f in sorted(os.listdir(os.path.join(ROOT, "findings"))) if f.endswith(".md")]
doc_pairs = 0
for path in docs:
    with open(path, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            for n, h in pair.findall(line):
                doc_pairs += 1
                if joaat(n) != h:
                    bad("%s line %d: `%s` is %s, not %s" % (os.path.relpath(path, ROOT), i, n, joaat(n), h))
            for h, n in re.findall(r"`([0-9a-f]{8})` ([a-z][a-z0-9_]+_preset\d+)", line):
                doc_pairs += 1
                if joaat(n) != h:
                    bad("%s line %d: %s is %s, not %s" % (os.path.relpath(path, ROOT), i, n, joaat(n), h))

for e in errors:
    print("ERROR", e)
print("%d names, %d copied cars (%d parts), %d colours, %d test results, %d name/code pairs in the write-ups: %s"
      % (len(names), len(copies), sum(len(c["parts"]) for c in copies), len(paint["colours"]), len(rev), doc_pairs,
         "%d errors" % len(errors) if errors else "all good"))
sys.exit(1 if errors else 0)
