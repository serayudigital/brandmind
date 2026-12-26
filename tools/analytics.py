#!/usr/bin/env python3
"""Read a brand tracker and touchpoint export back as decisions.

Input TSV with header: segment, sampled, aware, associating and
optionally consistent, complaints and score (draft score recorded
when the work shipped). Reports counted awareness and association
rates, where association leaks after awareness, complaint cost
beside every segment, and score-versus-outcome bands. No
benchmark is imported; every comparison is internal and small
samples are named.

Usage: python3 tools/analytics.py tracker.tsv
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
            sampled = float(r.get("sampled") or 0); aware = float(r.get("aware") or 0)
            assoc = float(r.get("associating") or 0)
            consistent = float(r.get("consistent") or 0)
            complaints = float(r.get("complaints") or 0)
            score = float(r["score"]) if r.get("score") else None
        except ValueError:
            continue
        if sampled <= 0: continue
        parsed.append({"segment": r.get("segment", "?"), "sampled": sampled,
                       "aware": aware, "assoc": assoc, "consistent": consistent,
                       "complaints": complaints, "score": score})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    ts = sum(p["sampled"] for p in parsed); ta = sum(p["aware"] for p in parsed)
    tc = sum(p["assoc"] for p in parsed); tk = sum(p["complaints"] for p in parsed)
    print("Segments: %d  Sampled: %g  Aware: %g  Associating: %g  Complaints: %g" %
          (len(parsed), ts, ta, tc, tk))
    print("Counted awareness: %.1f%% of sampled%s" % (100 * ta / ts, "  [small sample]" if ts < 100 else ""))
    if ta > 0:
        print("Aware who repeat the association: %.1f%% over %g aware%s" %
              (100 * tc / ta, ta, "  [small sample]" if ta < 100 else ""))
    leak = [p for p in parsed if p["aware"] > 0]
    if leak:
        worst = min(leak, key=lambda x: x["assoc"] / x["aware"])
        print("\nWeakest association: %s at %.1f%% of its aware. Recognition without the association is fame for the category." %
              (worst["segment"], 100 * worst["assoc"] / worst["aware"]))
    for p in sorted(parsed, key=lambda x: -x["sampled"]):
        ar = 100 * p["aware"] / p["sampled"]
        cr = 100 * p["assoc"] / p["aware"] if p["aware"] else 0
        print("  %-16s sampled=%g aware=%.1f%% associating-of-aware=%.1f%% consistent=%g complaints=%g" %
              (p["segment"], p["sampled"], ar, cr, p["consistent"], p["complaints"]))
    comp = [p for p in parsed if p["sampled"] > 0]
    worst_c = max(comp, key=lambda x: x["complaints"] / x["sampled"])
    if worst_c["complaints"] > 0:
        print("\nHighest complaint cost: %s at %.1f per 100 sampled. Read it beside its awareness." %
              (worst_c["segment"], 100 * worst_c["complaints"] / worst_c["sampled"]))
    scored = [p for p in parsed if p["score"] is not None and p["aware"] > 0]
    if scored:
        print("\nScore versus outcome (counted association-of-aware by score band):")
        for lo, hi in ((80, 101), (65, 80), (50, 65), (0, 50)):
            band = [p for p in scored if lo <= p["score"] < hi]
            aware = sum(p["aware"] for p in band); assoc = sum(p["assoc"] for p in band)
            if band and aware > 0:
                print("  score %d-%d: %g aware, %.1f%% repeat the association%s" %
                      (lo, hi - 1, aware, 100 * assoc / aware,
                       "  [small sample]" if aware < 100 else ""))
    print("\nDecisions, not weather: fund the association, fix the leaking touchpoint, keep the sample frame fixed.")
    return 0
if __name__ == "__main__": sys.exit(main())
