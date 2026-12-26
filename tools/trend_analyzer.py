#!/usr/bin/env python3
"""Rank association and category-code opportunities, with decay.

Input TSV with header: opportunity, fit, distinctiveness,
credibility, readiness, decay - each 0 to 10, judged by the team
from its own customers, support queue, sales calls and public
pages read by hand. Audience fit and distinctiveness outweigh
readiness, because a fashionable code this audience misattributes
is not an opportunity.

Usage: python3 tools/trend_analyzer.py opportunities.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, sys
WEIGHTS = {"fit": 0.30, "distinctiveness": 0.30, "credibility": 0.20,
           "readiness": 0.10, "decay": -0.10}
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            vals = {k: float(r.get(k) or 0) for k in WEIGHTS}
        except ValueError:
            continue
        if not r.get("opportunity"): continue
        score = sum(vals[k] * w for k, w in WEIGHTS.items()) * 10
        weakest = min(("fit", "distinctiveness", "credibility", "readiness"), key=lambda k: vals[k])
        parsed.append((score, r["opportunity"], vals, weakest))
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    parsed.sort(key=lambda x: -x[0])
    for score, name, vals, weakest in parsed:
        print("%5.1f  %s  (fit %g, distinctiveness %g, credibility %g, readiness %g, decay %g) weakest: %s" %
              (score, name, vals["fit"], vals["distinctiveness"], vals["credibility"],
               vals["readiness"], vals["decay"], weakest))
    print("Test the top fit-and-distinctiveness rows first, bounded, with a decision rule written before spend.")
    return 0
if __name__ == "__main__": sys.exit(main())
