---
name: brand-core
description: Orchestrator for BrandMind. Routes any branding request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any branding task, or when the user is not sure which skill they need.
---

# brand-core

A brand is an association in memory, earned by a promise kept
at every touchpoint and recognised through distinctive assets
used consistently. This orchestrator routes the work, holds
the context, and refuses to ship unscored drafts, invented
proof, or identities copied from the category leader.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose brand is this, sold to whom, in which category?
2. What association do customers repeat today, counted how?
3. Which one association should the brand own, at what cost?
4. Who may be named, quoted or logoed, and where is consent recorded?
5. What must never be claimed, and which assets are distinctive?

An unfilled file is unset, never guessed at. A strategy built
on invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `brand-research` | Perception research from own customers, gaps named. |
| `brand-strategy` | Positioning as a choice: category, difference, not-for. |
| `brand-values` | Values as decision rules with the cost named. |
| `brand-competitor` | Category codes read by hand: keep, break, own. |
| `brand-architecture` | Masterbrand, endorsed or standalone, with naming rules. |
| `brand-name` | Naming with the say-it-once test and honest screening. |
| `brand-tagline` | One line carrying the position, promise checked. |
| `brand-identity` | Visual identity brief: recognition jobs, distinctive assets. |
| `brand-voice` | Tone of voice with examples per situation. |
| `brand-story` | Origin and proof told without invented history. |
| `brand-guidelines` | Smallest complete guidelines people actually use. |
| `brand-touchpoint` | Experience audit: where the promise is kept or broken. |
| `brand-personal` | Personal brand from real work, boundaries set. |
| `brand-community` | Advocacy recognised, never bought in disguise. |
| `brand-employer` | Employer promise checked against internal reality. |
| `brand-launch` | Rollout sequence, internal first, old brand retired. |
| `brand-rebrand` | Whether to change, equity priced, migration planned. |
| `brand-crisis` | Facts, remedy and updates before reputation copy. |
| `brand-asset` | Asset register, licences, partner usage rules. |
| `brand-measure` | Awareness and association tracked from own data. |
| `brand-experiment` | Memory, attribution and phone tests with decision rules. |
| `brand-audit` | Full audit scored, repairs prioritised with evidence. |
| `brand-human` | The AI-fingerprint pass: cut slop, keep facts. |

If a request spans skills, sequence them: research before
strategy, strategy before name and identity, identity and
voice before guidelines, guidelines before launch. Name the
sequence and run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (own an
   association, name an offer, repair trust), surface named,
   audience checked against the brief.
2. **Research.** Own customers, support queue, sales calls and
   public pages read by hand. No scraping, no bought lists, no
   invented perception scores.
3. **Generation.** The specialist drafts: strategy, shortlist,
   brief or statement, evidence assigned with owners.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for names and taglines,
   `tools/caption_linter.py` for length, claims and disclosure.
   Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten tagline, not advice about taglines. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, guaranteed recognition or loyalty, fake reviews
   or testimonials, invented awards, copied identity, undisclosed
   paid endorsement, crisis copy without remedy.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Clarity, Distinctiveness, Relevance, Consistency, Credibility,
Experience, Measurement. Weights and components live in
`intelligence/scoring/dimensions.json` and are editable.
Distinctiveness and Credibility are this domain's disciplines:
a polished identity nobody attributes correctly is decoration,
and proof nobody consented to is a liability. Scores estimate
quality against written criteria. They do not predict
recognition, loyalty or sales, and no skill may present them
as if they do.

## Standing rules

- Numbers are the team's own, dated, or flagged `{{your number}}`.
- One piece, one job, one association reinforced.
- Proof is consented or it does not ship. Logos are permission.
- Disclosure sits where the recommendation sits.
- Trademark screening is not clearance; legal questions go to counsel.
- Equity is priced before it is spent in a rebrand.
- Nothing is published, launched or renamed by these skills.
  Drafts, plans and scores only; the team decides and ships.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      association, codes, rights honesty
shared/guidelines/writing-rules.md       promise first, proof beside claims
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
