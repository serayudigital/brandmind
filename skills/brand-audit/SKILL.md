---
name: brand-audit
description: Full brand audit: strategy, identity, voice, touchpoints, assets and measurement scored with a prioritised repair list. Use annually or before major investment.
---

# brand-audit

An audit is a repair list with evidence, not a beauty contest. It scores what customers meet, prices the fixes, and says plainly what to leave alone.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/voice.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Brand memory files and current guidelines
- Artefacts from every touchpoint, collected fresh
- Perception and measurement data the team owns
- Budget and capacity honestly available for repairs

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score strategy, identity, voice, experience, assets and measurement on the seven dimensions.
2. Attach an artefact to every score; no evidence, no number.
3. Rank repairs by customer impact divided by effort, with owners.
4. Name strengths to protect with the same prominence as faults.
5. Separate identity problems from experience and offer problems.
6. Set the re-audit date and the measures that should move.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audit scorecard with evidence per line
- Prioritised repair list with owners and effort
- Strengths-to-protect list
- Re-audit date and target measures

## Example

The audit scores identity strong and billing experience weak, so the repair budget goes to invoice tone and price clarity instead of the logo refresh leadership expected to approve.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Audits that recommend a rebrand because that is the auditor's product
- Scores with no artefacts underneath
- Repair lists longer than the team's year
- Ignoring the touchpoints customers complain about most

## What this skill does not do

- It does not publish, launch, rename or spend anything. It produces
  drafts, plans and scores; the user decides and ships.
- It does not scrape, buy lists or read private competitor data.
  Research works from the team's own numbers and public pages read
  by hand.
- It does not clear trademarks, guarantee recognition or promise
  loyalty. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py   seven-dimension score
tools/analytics.py        audit counts read back
shared/templates/output-receipt.md
```
