#!/usr/bin/env python3
"""Rank brand variants by remembered or attributed per 100 tested.

Input TSV with header: variant, tested, remembered and optionally
misattributed and misspelled. Raw counts sit beside every winner,
misattribution is read beside memory, and small samples are
named small, because a rate on 30 tested is a coin flip wearing
a percentage.

Usage: python3 tools/swipe.py variants.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, sys
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            tested = float(r.get("tested") or 0); rem = float(r.get("remembered") or 0)
            mis = float(r.get("misattributed") or 0); spell = float(r.get("misspelled") or 0)
        except ValueError:
            continue
        if tested <= 0: continue
        parsed.append({"variant": r.get("variant", "?"), "tested": tested,
                       "rem": rem, "mis": mis, "spell": spell,
                       "rate": 100.0 * rem / tested,
                       "mrate": 100.0 * mis / tested})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    parsed.sort(key=lambda x: -x["rate"])
    rates = sorted(p["rate"] for p in parsed)
    median = rates[len(rates) // 2] if len(rates) % 2 else (rates[len(rates)//2 - 1] + rates[len(rates)//2]) / 2
    print("Median: %.1f remembered per 100 tested over %d variants" % (median, len(parsed)))
    for p in parsed:
        flag = "  [small sample]" if p["tested"] < 100 else ""
        print("%6.1f/100  remembered=%g misattributed=%g misspelled=%g tested=%g  %s%s" %
              (p["rate"], p["rem"], p["mis"], p["spell"], p["tested"], p["variant"], flag))
    worst = max(parsed, key=lambda x: x["mrate"])
    if worst["mis"] > 0:
        print("Highest misattribution: %s at %.1f per 100 tested. Memory credited to a competitor is spend for them." %
              (worst["variant"], worst["mrate"]))
    print("Copy the cause, not the surface: distinctive assets and sayability, not decoration.")
    return 0
if __name__ == "__main__": sys.exit(main())
