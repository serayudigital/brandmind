<p align="center">
  <img src="assets/brandmind.png" alt="BrandMind - Branding intelligence &amp; agent skills" width="100%">
</p>

# BrandMind

**Branding intelligence & agent skills.**

A branding toolkit that scores what it produces. Not a logo
generator or a naming toy - a set of skills that hand you a
perception baseline, a position, a name shortlist or an audit,
the scores that say where it is weak, and the one thing to fix
next. Built for how brands actually work: an association
customers repeat, distinctive assets used consistently, proof
that is consented, experience that keeps the promise at the
invoice and the apology, and measurement honest about what it
cannot see.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose brand this is,
which association customers repeat today, which one the brand
will own and at what cost, who consented to be named or
quoted, which assets are distinctive, and what may never be
claimed.

Every skill reads them. The result is that no skill ever asks
"what do we sell?" twice, and a sales page, an apology and an
invoice sound like one company. Consent and the
prohibited-claims list live in one place, so neither is
improvised under launch pressure.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Clarity,
Distinctiveness, Relevance, Consistency, Credibility,
Experience, Measurement - each broken into weighted
components. Distinctiveness and Credibility are this domain's
disciplines: a polished identity nobody attributes correctly
is decoration, and proof nobody consented to is a liability.
A guaranteed-recognition claim, fake reviews, an invented
award, a copied identity or an undisclosed paid endorsement
fails validation outright; it is not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what a name must carry, why
customers refer, how branded search lands home, which category
signals may be acted on, and how to read tracker counts
without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you export yourself and give them back
as a decision. `analytics.py` reads your tracker and touchpoint
rows - sampled, aware, associating, consistent - and answers
where recognition leaks and which touchpoint breaks the
promise. `swipe.py` ranks name, tagline and identity variants
by remembered or correctly attributed per 100 tested, with
misattribution beside every winner and small samples named as
small. `trend_analyzer.py` ranks association and category-code
opportunities you observed against fit, distinctiveness,
credibility, readiness and decay.

None has a benchmark in it, because there is no published
benchmark for a healthy brand in your segment. They compare
your rows to each other and tell you when the sample is too
small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a
draft - including a name nobody can spell, proof nobody
consented to, or a crisis statement with no remedy in it.

---

## Install

```bash
/plugin marketplace add serayudigital/brandmind
/plugin install brandmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/brandmind
```

Then set up your brand memory - ten minutes, and it is the
difference between brand work you ship and brand work you redo:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `brand-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `brand-research` | Perception research from own customers, gaps named. |
| `brand-strategy` | Positioning as a choice: category, difference, not-for. |
| `brand-values` | Values as decision rules with the cost named. |
| `brand-competitor` | Category codes read by hand: keep, break, own. |
| `brand-architecture` | Masterbrand, endorsed or standalone, with naming rules. |

### Identity and expression

| Skill | What it does |
| --- | --- |
| `brand-name` | Naming with the say-it-once test and honest screening. |
| `brand-tagline` | One line carrying the position, promise checked. |
| `brand-identity` | Visual identity brief: recognition jobs, distinctive assets. |
| `brand-voice` | Tone of voice with examples per situation. |
| `brand-story` | Origin and proof told without invented history. |
| `brand-guidelines` | Smallest complete guidelines people actually use. |

### Experience and community

| Skill | What it does |
| --- | --- |
| `brand-touchpoint` | Experience audit: where the promise is kept or broken. |
| `brand-personal` | Personal brand from real work, boundaries set. |
| `brand-community` | Advocacy recognised, never bought in disguise. |
| `brand-employer` | Employer promise checked against internal reality. |
| `brand-launch` | Rollout sequence, internal first, old brand retired. |
| `brand-rebrand` | Whether to change, equity priced, migration planned. |

### Trust and measurement

| Skill | What it does |
| --- | --- |
| `brand-crisis` | Facts, remedy and updates before reputation copy. |
| `brand-asset` | Asset register, licences, partner usage rules. |
| `brand-measure` | Awareness and association tracked from own data. |
| `brand-experiment` | Memory, attribution and phone tests with decision rules. |
| `brand-audit` | Full audit scored, repairs prioritised with evidence. |
| `brand-human` | The AI-fingerprint pass: cut slop, keep facts. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type strategy --keywords "friday counts"

# names and taglines, ranked for sayability and promise kept
python3 tools/hookscore.py taglines.txt --keywords "friday counts"

# the copy checks: length, claims, disclosure, remedy
python3 tools/caption_linter.py statement.txt --crisis
python3 tools/caption_linter.py endorsement.txt --ad

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# brand brief structure checks
python3 tools/beats.py brief.txt

# variants, ranked by remembered or attributed per 100 tested
python3 tools/swipe.py variants.tsv

# your tracker and touchpoint export, read back
python3 tools/analytics.py tracker.tsv

# association and category-code opportunities, ranked with decay
python3 tools/trend_analyzer.py opportunities.tsv
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a guaranteed-recognition
or loyalty claim, fake reviews or testimonials, an invented
award or customer, a copied identity, an undisclosed paid
endorsement, or a crisis statement without remedy. That makes
it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict recognition or loyalty.** Every score
  estimates quality against written criteria. The tools are
  checklists with weights: they are good at killing unspellable
  names and invented proof, and they cannot tell you which of
  two good identities the market will remember. Nothing that
  reads text can, because that is decided by exposure,
  experience and time.
- **It does not fabricate.** No invented customers, logos,
  awards, reviews or statistics under your name. Not even as a
  placeholder that looks plausible. If a number is needed and
  you did not supply it, the draft ships with
  `{{your number}}` in it and a flag.
- **It does not clear trademarks.** Screening finds obvious
  collisions by hand. Clearance is legal work for counsel, and
  no skill here will claim otherwise.
- **It does not scrape or copy.** No harvested contacts, no
  reading a competitor's private data, no identity borrowed
  from the category leader. Research works from your customers
  and public pages you read by hand.
- **It does not publish, launch or rename.** It produces
  drafts, plans and scores. You decide and ship, from your own
  accounts.
- **It does not promise a result.** It measures, and it tells
  you what it measured.

---

## Repository layout

```
serayudigital/brandmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + brand-core as the orchestrator
│   ├── brand-core/              the orchestrator
│   ├── brand-research/  brand-strategy/  brand-values/
│   ├── brand-name/  brand-tagline/  brand-identity/
│   ├── brand-touchpoint/  brand-rebrand/  brand-crisis/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              branding facts and writing rules
│   ├── knowledge/               tagline families, brand rubric, slop lexicon
│   ├── templates/               brand brief, name bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Brands.
