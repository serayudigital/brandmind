#!/usr/bin/env python3
"""Rank names and taglines for sayability and promise kept.

Families come from shared/knowledge/hooks.json. A line scores on
association words, length fit, specificity (moment, audience,
condition) and family shape. Guaranteed, superlative and slop
language sinks a line. A short single word is read as a name and
judged on spelling risk: length, doubled letters, silent-letter
shapes a stranger would mistype after one hearing.

Usage: python3 tools/hookscore.py taglines.txt --keywords "friday counts"
Exit code: 0, or 2 on no input.
"""
import argparse, re, sys
SINK = ("guaranteed", "number one", "#1", "world-class", "industry-leading",
        "seamless", "elevate", "revolutionize", "next level", "synergy",
        "best-in-class", "cutting-edge")
FAMILIES = [
    ("outcome", re.compile(r"\bby friday\b|\breconciled\b|\bwithout\b|\bcounts\b", re.I)),
    ("audience", re.compile(r"\bfor\b.*\b(distributors|teams|owners|shops|warehouses)\b", re.I)),
    ("method", re.compile(r"\bwithout the\b|\binstead of\b|\bno more\b", re.I)),
    ("enemy", re.compile(r"\bend the\b|\bstop\b|\bno more\b.*\britual\b", re.I)),
    ("plain_descriptor", re.compile(r"\b(software|service|checklist|workflow|tool)\b", re.I)),
]
def score_line(t, kw):
    low = t.lower(); s = 40.0; notes = []
    if kw and any(k in low for k in kw): s += 25; notes.append("association words present")
    elif kw: notes.append("association words missing")
    if 12 <= len(t) <= 60: s += 15; notes.append("length fits its surface")
    elif len(t) > 60: s -= 10; notes.append("long for a lockup or footer")
    if "," in t or ":" in t: s += 5; notes.append("qualifier present")
    fam = next((name for name, rx in FAMILIES if rx.search(t)), "plain")
    if fam != "plain": s += 5
    if " " not in t.strip():
        fam = "name"
        if len(t) <= 9: s += 15; notes.append("short enough to repeat")
        else: s -= 10; notes.append("long name, spelling risk")
        if re.search(r"(.)\1", low): s -= 5; notes.append("doubled letter, phone-test risk")
        if re.search(r"(ph|ough|eigh|sch|cz|sz)", low): s -= 10; notes.append("hard-to-spell shape")
        if not re.search(r"[aeiou]", low): s -= 15; notes.append("no vowel, unpronounceable")
    for c in SINK:
        if c in low: s -= 35; notes.append("superlative/slop: " + c)
    return max(0.0, min(100.0, s)), fam, notes
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    args = ap.parse_args()
    try: lines = [l.strip() for l in open(args.file, encoding="utf-8") if l.strip()]
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not lines: print("error: empty input", file=sys.stderr); return 2
    kw = [args.keywords.strip().lower()] if args.keywords.strip() else []
    ranked = sorted(((score_line(t, kw), t) for t in lines), key=lambda x: -x[0][0])
    for (s, fam, notes), t in ranked:
        print("%5.1f  [%s] %s" % (s, fam, t))
        if notes: print("       " + "; ".join(notes))
    print("Weakest fix: say it once to a stranger; if they cannot repeat, spell and search it, shorten or simplify.")
    return 0
if __name__ == "__main__": sys.exit(main())
