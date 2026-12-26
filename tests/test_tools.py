#!/usr/bin/env python3
"""Tests over the 9 tools and the pack itself. Standard library only.

Run: python tests/test_tools.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, check, draft_file, run_tool, summary

TOOLS = ["content_scorer.py", "hookscore.py", "caption_linter.py",
         "humanizer.py", "detector.py", "beats.py", "swipe.py",
         "analytics.py", "trend_analyzer.py"]
EXPECTED_SKILLS = 24

GOOD_STRATEGY = """Tagline: Counts reconciled by Friday
Audience: Multi-site distributors, segment counted from buyers, not for single-site shops where a spreadsheet still works
Category: Stock reconciliation software and workflow checklist
Promise: Friday counts reconciled across two warehouses without the spreadsheet ritual
Proof: Peer distributor case study, consented and dated, permission recorded
Identity: Own colour off the blue shelf, Friday-check shape as distinctive asset, contrast pairs in the guideline, asset register current version
Voice: Plain and specific, never-say lines respected
Touchpoint: Homepage, invoice and support reply, onboarding moment
Limits: Returns still need a manual check; that limit is named before signup, price shape stated, cancel terms visible
Metric: Unaided Friday association against own baseline tracker, counted sample with date range, decision is keep or revise on the review date
Next: See the checklist, fifteen minutes to set up
Friday counts across two warehouses are usually where spreadsheets break. How does your team reconcile counts today when a delivery arrives short?
A peer distributor cut Friday reconciliation hours with a workflow instead of the spreadsheet ritual. The spreadsheet alternative honestly wins for single-site shops; that category code is respected, not copied.
The experience keeps the promise at billing and support: honest price, refund terms stated, and a recheck remedy with next update when an import goes wrong.
"""
GOOD_CRISIS = """Headline: Our import double-counted returns on Tuesday
Audience: Distributors using the returns import this week
Category: Stock reconciliation software
Promise: Friday counts reconciled, with the error named plainly
Proof: Incident log dated Tuesday, consented customer notice
Touchpoint: Status page, support reply and invoice note
Limits: March counts need a manual recheck; that limit is real
Metric: Affected accounts counted against own baseline, sample dated, decision on the review date
We are sorry. Our fault: the import double-counted returns on Tuesday.
Remedy: free recheck for every affected account and refund of the import fee. Next update on Friday with the fix and what changed.
"""

# ---------- pack structure ----------
skills_dir = os.path.join(REPO, "skills")
skill_names = sorted(os.listdir(skills_dir))
check("24 skills", len(skill_names) == EXPECTED_SKILLS, str(skill_names))
check("orchestrator present", "brand-core" in skill_names)
readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
for name in skill_names:
    path = os.path.join(skills_dir, name, "SKILL.md")
    check(name + " SKILL.md exists", os.path.exists(path))
    text = open(path, encoding="utf-8").read()
    check(name + " frontmatter name", text.startswith("---\nname: " + name + "\n"))
    check(name + " frontmatter description", "\ndescription: " in text)
    check(name + " in README", "`%s`" % name in readme)
    for tool in re.findall(r"tools/([a-z_]+)\.py", text):
        check(name + " tool exists " + tool,
              os.path.exists(os.path.join(REPO, "tools", tool + ".py")))
    check(name + " no em dash", "\u2014" not in text and "\u2013" not in text)
    if name != "brand-core":
        for section in ("## Inputs", "## Workflow", "## Output", "## Example", "## Traps"):
            check(name + " has " + section, section in text)

for tool in TOOLS:
    check("tool exists " + tool, os.path.exists(os.path.join(REPO, "tools", tool)))
    check("tool in README " + tool, tool in readme)

brand_files = []
for root, _dirs, files in os.walk(os.path.join(REPO, "shared", "brand-memory")):
    brand_files += [f for f in files if f.endswith(".md")]
check("brand memory 11 files", len(brand_files) == 11, str(brand_files))

for layer in ("hooks", "retention", "seo", "trends", "performance"):
    d = os.path.join(REPO, "intelligence", layer)
    check("intelligence " + layer, os.path.isdir(d) and os.listdir(d))

dims = json.load(open(os.path.join(REPO, "intelligence/scoring/dimensions.json"), encoding="utf-8"))
check("7 dimensions", len(dims["dimensions"]) == 7)
check("dimension weights sum 100", sum(d["weight"] for d in dims["dimensions"]) == 100)
for d in dims["dimensions"]:
    check(d["id"] + " components sum 100",
          sum(c["weight"] for c in d["components"]) == 100)
for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
            "shared/knowledge/hooks.json", "shared/knowledge/profile_rubric.json",
            "shared/knowledge/slop.json"):
    try:
        json.load(open(os.path.join(REPO, rel), encoding="utf-8")); ok = True
    except Exception:
        ok = False
    check("valid JSON " + rel, ok)
plugin = json.load(open(os.path.join(REPO, ".claude-plugin/plugin.json"), encoding="utf-8"))
check("plugin name brandmind", plugin["name"] == "brandmind")
check("readme banner", "assets/brandmind.png" in readme)
check("readme install", "/plugin install brandmind@serayu-mind" in readme)
check("readme no em dash", "\u2014" not in readme and "\u2013" not in readme)
check("readme MIT license", "MIT. See [LICENSE](LICENSE)." in readme)
check("readme closing", "Smarter Agents. Better Brands." in readme)

# ---------- scorer ----------
good = draft_file(GOOD_STRATEGY)
rc, out = run_tool("content_scorer.py", good, "--type", "strategy", "--keywords", "friday counts")
check("scorer good strategy passes", rc == 0, out)
check("scorer names weakest", "Weakest:" in out, out)
rc, out = run_tool("content_scorer.py", good, "--type", "strategy", "--json")
data = json.loads(out)
check("scorer json total", data["total"] >= 65, str(data["total"]))
check("scorer json 7 dimensions", len(data["dimensions"]) == 7)
rc, out = run_tool("content_scorer.py", draft_file(GOOD_CRISIS), "--type", "crisis")
check("scorer good crisis passes", rc == 0, out)

def expect_fail(name, text, *args):
    rc, out = run_tool("content_scorer.py", draft_file(text), *args)
    check(name, rc == 1 and "FAIL:" in out, out)

expect_fail("fail guaranteed recognition", GOOD_STRATEGY + "\nWe offer guaranteed recognition for every account.\n", "--type", "strategy")
expect_fail("fail fake reviews", GOOD_STRATEGY + "\nThen buy reviews to look established.\n", "--type", "strategy")
expect_fail("fail copied identity", GOOD_STRATEGY + "\nCopy their logo shape so buyers trust us faster.\n", "--type", "identity")
expect_fail("fail superlative no proof",
            "Tagline: The number one brand for counts\nBody text here.\n", "--type", "tagline")
expect_fail("fail invented proof",
            "Tagline: Counts reconciled\nTrusted by thousands of happy customers everywhere.\n", "--type", "strategy")
expect_fail("fail endorsement no disclosure",
            "Tagline: A tool for counts\nOur paid endorsement pick below.\n", "--type", "personal")
expect_fail("fail placeholder", "Tagline: {{tagline}}\nBody.\n", "--type", "tagline")
expect_fail("fail crisis no accountability",
            "Headline: An incident occurred\nMistakes were made. Remedy details follow.\n", "--type", "crisis")
expect_fail("fail crisis no remedy",
            "Headline: We are sorry\nSorry, our fault entirely.\n", "--type", "crisis")
expect_fail("fail trademark clearance claimed",
            "Headline: Newname\nTrademark cleared, launch it.\n", "--type", "name")
rc, out = run_tool("content_scorer.py", draft_file(""))
check("scorer empty exit 2", rc == 2, out)

# ---------- hookscore ----------
lines_file = draft_file("World-class seamless brand solutions\nCounts reconciled by Friday\nSchphlex\nCountly\n")
rc, out = run_tool("hookscore.py", lines_file, "--keywords", "counts")
lines = [l for l in out.splitlines() if l.strip() and l.strip()[0].isdigit()]
check("hookscore ranks specific first", "by Friday" in lines[0], out)
check("hookscore sinks slop", "World-class" not in lines[0], out)
check("hookscore flags hard spelling", "spelling" in out or "hard-to-spell" in out, out)

# ---------- caption linter ----------
rc, out = run_tool("caption_linter.py", draft_file(GOOD_CRISIS), "--crisis")
check("linter good crisis READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Headline: Update\nMistakes were made.\n"), "--crisis")
check("linter crisis needs accountability and remedy", rc == 1 and "FAIL:" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Headline: A tool worth seeing\nText.\n"), "--ad")
check("linter ad needs disclosure", rc == 1, out)
rc, out = run_tool("caption_linter.py", draft_file("Tagline: {{tagline}}\nText.\n"))
check("linter placeholder fails", rc == 1, out)

# ---------- humanizer / detector ----------
slop = draft_file("In today's fast-paced world, delve into seamless solutions to elevate your brand. Furthermore, rest assured it works.\n")
rc, out = run_tool("humanizer.py", slop)
check("humanizer cuts slop", rc == 0 and "fast-paced" not in out and "delve" not in out, out)
rc, out = run_tool("humanizer.py", draft_file("Guaranteed recognition with fake reviews included.\n"))
check("humanizer refuses fake proof", rc == 1 and "REFUSED" in out, out)
rc, out = run_tool("detector.py", slop)
check("detector counts slop", "Slop hits:" in out and "density" in out.lower(), out)
rc, out = run_tool("detector.py", draft_file("The second warehouse opens in March. Counts reconcile on Fridays.\n"))
check("detector clean draft", "no listed slop" in out, out)

# ---------- beats ----------
brief = draft_file("Audience: multi-site distributors, not for single-site\nCategory: stock reconciliation software\nPromise: Friday counts reconciled without the ritual\nProof: peer case study, consented and dated\nIdentity: Friday-check shape, own colour, contrast pairs\nTouchpoint: homepage, invoice, support reply\nLimits: returns need a manual check\nMetric: unaided association vs own baseline, counted sample\nNext: see the checklist\n")
rc, out = run_tool("beats.py", brief)
check("beats complete brief READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("beats.py", draft_file("Make a logo.\n"))
check("beats missing flagged", rc == 1 and "MISSING" in out, out)

# ---------- swipe / analytics / trend ----------
swipe = draft_file("variant\ttested\tremembered\tmisattributed\tmisspelled\nplain-name\t200\t150\t10\t4\ncoined-name\t200\t90\t40\t55\ntiny\t30\t20\t2\t1\n", ".tsv")
rc, out = run_tool("swipe.py", swipe)
check("swipe ranks rate first", out.splitlines()[1].endswith("plain-name"), out)
check("swipe flags small sample", "small sample" in out, out)
check("swipe names misattribution", "misattribution" in out, out)

tracker = draft_file(
    "segment\tsampled\taware\tassociating\tconsistent\tcomplaints\tscore\n"
    "multi-site\t400\t320\t240\t300\t8\t86\n"
    "single-site\t300\t180\t60\t150\t3\t78\n"
    "prospects\t500\t200\t40\t90\t25\t55\n", ".tsv")
rc, out = run_tool("analytics.py", tracker)
check("analytics awareness", "Counted awareness" in out, out)
check("analytics weakest association", "Weakest association" in out and "prospects" in out, out)
check("analytics complaint cost", "Highest complaint cost" in out and "prospects" in out, out)
check("analytics score bands", "Score versus outcome" in out, out)

trend = draft_file(
    "opportunity\tfit\tdistinctiveness\tcredibility\treadiness\tdecay\n"
    "friday association\t9\t9\t8\t6\t2\n"
    "fashionable gradient\t3\t4\t5\t10\t1\n", ".tsv")
rc, out = run_tool("trend_analyzer.py", trend)
check("trend fit and distinctiveness beat raw readiness",
      out.splitlines()[0].split("  ")[1].startswith("friday association"), out)

sys.exit(summary())
