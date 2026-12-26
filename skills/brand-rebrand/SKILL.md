---
name: brand-rebrand
description: Rebranding decisions: whether to change, how much equity to keep, migration cost and risk, evolution versus revolution. Use when the current brand feels tired or wrong.
---

# brand-rebrand

Most rebrands are boredom with a budget. The discipline is proving the current brand costs more than changing it, then keeping every asset customers use to find you.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Perception baseline and equity inventory: name, colour, shape, associations
- Evidence the brand blocks growth: confusion, misattribution, wrong audience
- Cost of change: surfaces, packaging, legal, customer relearning
- What must not change: promises, prices, people, data

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Diagnose before designing: is the problem identity, experience or offer?
2. Inventory equity and price its loss; recognition is an asset on the balance sheet of memory.
3. Choose evolution or revolution with the evidence written down.
4. Prototype the change on low-risk surfaces and measure recognition.
5. Plan migration with brand-launch; budget for confusion honestly.
6. Set the review date and the metric that would prove the change worked.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rebrand diagnosis with evidence
- Equity inventory and keep-versus-change decisions
- Evolution or revolution recommendation with costs
- Migration and measurement plan

## Example

Research shows customers love the name and colour but misread the category from the tagline. The rebrand becomes a tagline and descriptor change, saving the recognition the team was about to spend.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Rebranding because leadership is tired of looking at it
- Throwing away distinctive assets competitors would pay for
- New identity, same broken experience, same reviews
- No baseline, so success can be declared regardless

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
tools/analytics.py        equity counts read back
tools/content_scorer.py   seven-dimension score
shared/templates/output-receipt.md
```
