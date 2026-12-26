---
name: brand-story
description: Brand story with receipts: origin, enemy, proof and customer as hero, told without invented history. Use for about pages, pitches and onboarding.
---

# brand-story

A story is evidence arranged so it can be remembered. Invented founding myths and borrowed struggles are found out, and the correction costs more than the story earned.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- True origin facts with dates and people who can confirm them
- The problem or enemy the brand exists against, in customer words
- Customer stories with consent recorded
- Milestones that changed what the brand could promise

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open on the customer's problem, not the founder's biography.
2. Name the enemy as a situation or habit, never a competitor or a customer group.
3. Tell the turn: what was tried, what failed, what the brand does differently now.
4. Place consented customer proof where the claim sits.
5. Cut any scene that cannot be verified by someone still reachable.
6. End with the promise the story obliges the brand to keep, and its limits.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Story in three lengths: one line, one paragraph, one page
- Fact-check list: every scene with its source
- Customer proof placed beside claims, consented and dated
- Enemy and promise stated in customer words

## Example

The story opens on a distributor recounting shelves at midnight before an audit, not on two founders in a garage. The enemy is the Friday spreadsheet ritual; the proof is a consented customer who stopped doing it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Founding myths polished until nobody recognises them
- Customer as audience while the brand plays hero
- Struggles borrowed from other companies' stories
- Stories that promise a character the support queue contradicts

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
tools/humanizer.py        the fingerprint pass
shared/templates/output-receipt.md
```
