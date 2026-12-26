#!/usr/bin/env python3
"""Copy lint for a branding draft.

Checks headline/tagline length, placeholders, superlative and
guarantee language, paragraph walls and, with --ad, disclosure;
with --crisis, specific accountability plus remedy or next
update. Labelled lines Headline:/Tagline:/Disclosure: are read
as those parts.

Usage: python3 tools/caption_linter.py statement.txt --crisis
       python3 tools/caption_linter.py endorsement.txt --ad
Exit code: 1 when a check fails, 0 when READY, 2 on no input.
"""
import argparse, re, sys
PRESSURE = ("guaranteed recognition", "guaranteed loyalty", "number one brand",
            "#1 brand", "world-class", "industry-leading", "seamless solutions",
            "elevate your brand", "fake reviews", "astroturf")
FIELDS = r"^(Headline|Tagline|Audience|Category|Promise|Proof|Identity|Voice|Touchpoint|Limits|Metric|Next|Disclosure):\s*(.+)$"
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    ap.add_argument("--ad", action="store_true", help="require disclosure")
    ap.add_argument("--crisis", action="store_true", help="require accountability and remedy")
    args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    fields = {}
    for line in text.splitlines():
        m = re.match(FIELDS, line.strip())
        if m:
            key = m.group(1).lower()
            if key == "tagline": key = "headline"
            fields.setdefault(key, []).append(m.group(2).strip())
    problems, warnings = [], []
    headline = (fields.get("headline") or [""])[0]
    if len(headline) > 60:
        warnings.append("headline/tagline %d chars, long for a lockup" % len(headline))
    kw = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
    for k in kw:
        if headline and k not in headline.lower():
            warnings.append("association words '%s' missing from headline" % k)
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        problems.append("unfilled placeholder")
    low = text.lower()
    for phrase in PRESSURE:
        if phrase in low:
            problems.append("superlative or fake-proof language: " + phrase)
    if "—" in text or "–" in text:
        warnings.append("em dash or en dash present; public copy uses a plain hyphen")
    body = "\n".join(l for l in text.splitlines() if not re.match(FIELDS, l.strip()))
    for para in body.split("\n\n"):
        if len(para.split()) > 120:
            warnings.append("paragraph wall: %d words" % len(para.split()))
    if args.ad and not fields.get("disclosure") and "disclosure" not in low:
        problems.append("--ad draft without Disclosure: line")
    if args.crisis:
        if not any(p in low for p in ("sorry", "apolog", "our fault", "we caused")):
            problems.append("--crisis draft without specific accountability")
        if not any(p in low for p in ("refund", "remedy", "fix", "recheck",
                                      "next update", "we will update")):
            problems.append("--crisis draft without remedy or next update")
    for p in problems: print("FAIL: " + p)
    for wn in warnings: print("WARN: " + wn)
    print("READY" if not problems else "NOT READY: %d failure(s)" % len(problems))
    return 1 if problems else 0
if __name__ == "__main__": sys.exit(main())
