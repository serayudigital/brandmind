#!/usr/bin/env python3
"""The seven-dimension score for a branding draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: optional labelled lines are read as those parts -
"Headline:"/"Tagline:", "Audience:", "Category:", "Promise:",
"Proof:", "Identity:", "Voice:", "Touchpoint:", "Limits:",
"Metric:", "Next:", "Disclosure:" - and the rest is the body.
The first two body lines are where relevance must land.

Scores estimate quality against written criteria. They do not
predict recognition, loyalty or sales.

Usage:
    python3 tools/content_scorer.py draft.txt --type strategy --keywords "friday counts"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["strategy", "name", "tagline", "identity", "voice", "story",
         "guideline", "rebrand", "crisis", "personal", "generic"]

FIXES = {
    "category_clear": "Name the category in words buyers already use.",
    "audience_named": "Name the audience on evidence, not demographics alone.",
    "promise_plain": "State the promise plainly enough to repeat after one hearing.",
    "difference_checkable": "State a difference a customer can check, not an adjective.",
    "codes_ownable": "Name the distinctive assets to own: colour, shape, phrase or format.",
    "competitor_gap": "Read the category codes and alternatives honestly, including doing nothing.",
    "audience_words": "Use the audience's own words for the problem and outcome, early.",
    "moment_fit": "Fit the moment and surface where this will actually be met.",
    "not_for": "Say who this is not for, so the wrong reader can leave.",
    "identity_consistent": "Apply the distinctive assets exactly as the guidelines specify.",
    "voice_consistent": "Follow the voice principles and respect the never-say lines.",
    "touchpoint_aligned": "Make this touchpoint keep the promise the advertising made.",
    "proof_consented": "Use consented, dated proof, or remove the claim.",
    "claims_true": "Make every claim checkable and name limits before signup.",
    "disclosure": "Disclose sponsored, paid or affiliate interest where the recommendation sits.",
    "experience_keeps_promise": "Describe the experience customers actually get, billing and support included.",
    "friction_named": "Make price, terms and effort to start visible before signup.",
    "recovery_path": "Name the remedy and next update when it goes wrong.",
    "baseline_own": "Compare to the team's own baseline, dated.",
    "metric_decision": "Name the decision the metric decides.",
    "sample_honest": "State the sample size; name small samples small.",
}
GUARANTEE = ("guaranteed recognition", "guaranteed loyalty", "guaranteed sales",
             "guarantee brand awareness", "guaranteed awareness",
             "double your brand", "10x your brand", "100% success",
             "guaranteed trademark", "trademark guaranteed")
FAKE_PROOF = ("fake reviews", "buy reviews", "paid reviews presented as",
              "astroturf", "fake testimonials", "invented award",
              "thousands of happy customers", "trusted by thousands")
COPYING = ("copy their logo", "use their logo", "mimic the leader",
           "look like the market leader", "borrow their identity",
           "same colours as the leader so")
SUPERLATIVE = ("number one brand", "#1 brand", "best brand in",
               "world's leading brand", "award-winning brand")
SLOP = ("in today's fast-paced world", "unlock the power of", "game-changer",
        "delve into", "cutting-edge", "synergy", "seamless solutions",
        "elevate your brand", "passionate about excellence",
        "holistic approach", "brand journey")

def read_brand(brand_dir):
    never, disclose = [], []
    for fname in ("voice.md", "prohibited-claims.md"):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            low = line.lower()
            for label, bucket in (("never say:", never), ("never claim:", never),
                                  ("always disclose:", disclose)):
                if label in low:
                    rest = line.split(":", 1)[1]
                    for part in rest.split(","):
                        part = part.strip().strip("{}").strip()
                        if part and "placeholder" not in part and "{{" not in part:
                            bucket.append(part.lower())
    return never, disclose

def parse(text):
    fields, body = {}, []
    for line in text.splitlines():
        m = re.match(r"^(Headline|Tagline|Audience|Category|Promise|Proof|Identity|Voice|Touchpoint|Limits|Metric|Next|Disclosure):\s*(.+)$", line.strip())
        if m:
            key = m.group(1).lower()
            if key == "tagline":
                key = "headline"
            fields.setdefault(key, []).append(m.group(2).strip())
        elif line.strip():
            body.append(line.strip())
    return fields, body

def clamp(v): return max(0.0, min(100.0, v))

def negated(low, phrase):
    i = low.find(phrase)
    if i < 0: return False
    start = max(low.rfind(".", 0, i), low.rfind("\n", 0, i)) + 1
    window = low[start:i]
    return any(n in window for n in ("no ", "never", "without", "refuse", "not "))

def score(text, dtype, keywords, brand_dir):
    fields, body = parse(text)
    low = text.lower(); words = re.findall(r"[a-z0-9']+", low)
    headline = (fields.get("headline") or [""])[0]
    kw = [k.strip().lower() for k in keywords if k.strip()]
    if not kw and fields.get("promise"):
        kw = [fields["promise"][0].lower()]
    first = " ".join(body[:2]).lower()
    fails = []
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        fails.append("unfilled placeholder")
    for phrase in GUARANTEE:
        if phrase in low and not negated(low, phrase):
            fails.append("guaranteed-result claim: " + phrase)
    for phrase in FAKE_PROOF:
        invented_only = phrase in ("thousands of happy customers",
                                   "trusted by thousands")
        if phrase in low and not negated(low, phrase) \
                and not (invented_only and fields.get("proof")):
            fails.append("fake or invented proof: " + phrase)
    for phrase in COPYING:
        if phrase in low and not negated(low, phrase):
            fails.append("copied identity: " + phrase)
    for phrase in SUPERLATIVE:
        if phrase in low and not fields.get("proof"):
            fails.append("superlative claim without proof: " + phrase)
    if ("sponsored" in low or "paid endorsement" in low or "affiliate" in low
            or "gifted product" in low or "we earn a commission" in low) \
            and not fields.get("disclosure") and "disclosure" not in low:
        fails.append("paid or sponsored endorsement without disclosure")
    if dtype == "crisis":
        if not any(p in low for p in ("sorry", "apolog", "our fault", "we caused")):
            fails.append("crisis statement without specific accountability")
        if not any(p in low for p in ("refund", "remedy", "fix", "recheck",
                                      "next update", "we will update")):
            fails.append("crisis statement without remedy or next update")
    if dtype == "name" and any(p in low for p in ("trademark cleared",
            "legally cleared", "clearance confirmed")):
        fails.append("trademark clearance claimed from screening")
    never, _ = read_brand(brand_dir)
    for phrase in never:
        if phrase and phrase in low:
            fails.append("prohibited phrase: " + phrase)

    kw_in = lambda s: any(k in s.lower() for k in kw) if kw else False
    has = lambda *ps: any(p in low for p in ps)
    comp = {}
    comp["category_clear"] = clamp(30 + 40 * bool(fields.get("category")) +
        30 * has("category", "software", "service", "tool", "checklist", "workflow"))
    comp["audience_named"] = clamp(30 + 40 * bool(fields.get("audience")) +
        30 * has("segment", "distributor", "multi-site", "owners", "teams", "buyers", "customers"))
    comp["promise_plain"] = clamp(25 + 40 * bool(fields.get("promise") or headline) +
        (35 * (kw_in(headline) or kw_in(first)) if kw else 20))
    if headline and len(headline) > 70:
        comp["promise_plain"] = min(comp["promise_plain"], 55)
    comp["difference_checkable"] = clamp(30 + 35 * (kw_in(low) or bool(fields.get("promise"))) +
        35 * has("instead of", "without the", "by friday", "check", "reconcile", "checkable"))
    comp["codes_ownable"] = clamp(30 + 40 * bool(fields.get("identity")) +
        30 * has("colour", "color", "shape", "distinctive asset", "type voice", "phrase we own"))
    comp["competitor_gap"] = clamp(30 + 70 * has("spreadsheet", "doing nothing",
        "alternative", "competitor", "category code", "status quo", "shelf"))
    comp["audience_words"] = clamp(25 + 40 * (kw_in(first) or bool(fields.get("audience"))) +
        35 * has("reconcile", "manual", "breaks", "friday", "counts"))
    comp["moment_fit"] = clamp(35 + 35 * bool(fields.get("touchpoint")) +
        30 * has("invoice", "onboarding", "support", "signage", "favicon", "footer", "moment"))
    comp["not_for"] = clamp(30 + 70 * has("not for", "single-site", "walk away",
        "spreadsheet still works", "not relevant"))
    comp["identity_consistent"] = clamp(35 + 35 * bool(fields.get("identity")) +
        30 * has("guideline", "contrast", "clear space", "asset register", "current version"))
    avg_sent = (len(words) / max(1, len(re.findall(r"[.!?]", " ".join(body))))) if words else 99
    comp["voice_consistent"] = clamp(95 - max(0, avg_sent - 18) * 3 -
                                12 * sum(p in low for p in SLOP))
    if fields.get("voice"):
        comp["voice_consistent"] = clamp(comp["voice_consistent"] + 5)
    comp["touchpoint_aligned"] = clamp(35 + 35 * bool(fields.get("touchpoint")) +
        30 * has("billing", "invoice", "support reply", "cancellation", "error message"))
    comp["proof_consented"] = clamp(30 + 45 * bool(fields.get("proof")) +
        25 * has("consented", "agreed to", "case study", "dated", "permission"))
    comp["claims_true"] = clamp(35 + 35 * bool(fields.get("limits")) +
        30 * has("does not", "not included", "manual", "limit", "cannot", "still need"))
    comp["disclosure"] = 90 if fields.get("disclosure") or not has(
        "sponsored", "paid endorsement", "affiliate", "gifted product",
        "we earn a commission") else 20
    comp["experience_keeps_promise"] = clamp(35 + 35 * bool(fields.get("touchpoint")) +
        30 * has("experience", "delivery", "support", "onboarding", "actually get"))
    comp["friction_named"] = clamp(30 + 35 * bool(re.search(r"(\$|rp|price|cost|free)", low)) +
        35 * has("terms", "effort", "start", "refund", "cancel", "no card"))
    comp["recovery_path"] = clamp(30 + 70 * has("remedy", "refund", "recheck",
        "next update", "apolog", "sorry", "fix it free"))
    comp["baseline_own"] = clamp(35 + 65 * has("baseline", "own tracker",
        "own numbers", "counted", "dated", "unaided"))
    comp["metric_decision"] = clamp(30 + 40 * bool(fields.get("metric")) +
        30 * has("decide", "decision", "review date", "metric"))
    comp["sample_honest"] = clamp(40 + 60 * has("sample", "counted", "dated",
        "small sample", "date range"))
    return comp, fails

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--type", default="strategy", choices=TYPES)
    ap.add_argument("--keywords", default=""); ap.add_argument("--json", action="store_true")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS); ap.add_argument("--brand", default=DEFAULT_BRAND)
    args = ap.parse_args()
    try:
        text = open(args.file, encoding="utf-8").read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip():
        print("error: empty input", file=sys.stderr); return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))["dimensions"]
    comp, fails = score(text, args.type, args.keywords.split(","), args.brand)
    dim_scores, weakest = {}, None
    for d in dims:
        total_w = sum(c["weight"] for c in d["components"])
        s = sum(comp.get(c["id"], 50) * c["weight"] for c in d["components"]) / total_w
        dim_scores[d["name"]] = round(s, 1)
        for c in d["components"]:
            v = comp.get(c["id"], 50)
            if weakest is None or v < weakest[1]:
                weakest = (c["id"], v, d["name"])
    total = round(sum(dim_scores[d["name"]] * d["weight"] for d in dims) / 100.0, 1)
    band = "STRONG" if total >= 80 else "SOLID" if total >= 65 else "WEAK" if total >= 50 else "POOR"
    if args.json:
        print(json.dumps({"type": args.type, "total": total, "band": band,
                          "dimensions": dim_scores, "components": {k: round(v,1) for k,v in comp.items()},
                          "weakest": {"component": weakest[0], "score": round(weakest[1],1),
                                      "dimension": weakest[2], "fix": FIXES.get(weakest[0], "")},
                          "fails": fails}, indent=2))
    else:
        print("BrandMind score (%s): %.1f %s" % (args.type, total, band))
        for name, s in dim_scores.items():
            print("  %-16s %5.1f" % (name, s))
        print("Weakest: %s (%.1f, %s) - %s" % (weakest[0].upper(), weakest[1], weakest[2], FIXES.get(weakest[0], "")))
        for f in fails:
            print("FAIL: " + f)
        print("Scores estimate quality against written criteria; they do not predict recognition, loyalty or sales.")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
