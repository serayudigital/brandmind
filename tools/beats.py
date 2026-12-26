#!/usr/bin/env python3
"""Brand brief structure checks.

Reads a brand brief, strategy draft or identity brief and checks
the beats branding work needs: audience named, category clear,
promise in audience words, consented proof, distinctive identity,
touchpoint served, limits named, metric with baseline, one next
step. Labelled lines Audience:, Category:, Promise:, Proof:,
Identity:, Touchpoint:, Limits:, Metric:, Next: are read as
those beats.

Usage: python3 tools/beats.py brief.txt
Exit code: 1 when a required beat is missing, 0 when READY, 2 on no input.
"""
import argparse, re, sys
BEATS = [
    ("audience", r"^Audience:\s*\S+", "name the segment and who this is not for"),
    ("category", r"^Category:\s*\S+", "name the shelf buyers already understand"),
    ("promise", r"^Promise:\s*\S+", "state the association to own in audience words"),
    ("proof", r"^Proof:\s*\S+", "attach consented, dated proof or none on purpose"),
    ("identity", r"^Identity:\s*\S+", "name the distinctive assets that must appear"),
    ("touchpoint", r"^Touchpoint:\s*\S+", "name the surface and moment this serves"),
    ("limits", r"^Limits:\s*\S+", "name what this does not claim or do"),
    ("metric", r"^Metric:\s*\S+", "name the decision metric, own baseline and sample"),
    ("next", r"^(Next|Ask):\s*\S+", "one small next step, or none on purpose"),
]
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    missing = []
    for name, pattern, fix in BEATS:
        ok = bool(re.search(pattern, text, re.I | re.M))
        print("%-10s %s" % (name, "ok" if ok else "MISSING - " + fix))
        if not ok: missing.append(name)
    if "baseline" not in text.lower():
        print("WARN: no own baseline named; perception without a baseline is weather")
        missing.append("baseline")
    print("READY" if not missing else "NOT READY: missing " + ", ".join(missing))
    return 1 if missing else 0
if __name__ == "__main__": sys.exit(main())
