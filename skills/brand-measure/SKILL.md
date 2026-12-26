---
name: brand-measure
description: Brand measurement from own data: awareness, association, consistency and preference tracked honestly over time. Use to prove or disprove brand work.
---

# brand-measure

Brand measurement is a baseline, a repeated question and the patience to compare like with like. Imported benchmarks and one-off surveys are weather reports for another city.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Baseline perception data and how it was collected
- Decisions measurement must inform: spend, rebrand, architecture
- Own channels for repeated sampling: customers, prospects, support
- Touchpoint consistency audits and complaint themes

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Fix the questions and sample frame; changing either resets the baseline.
2. Track unaided association before aided recognition; order matters.
3. Report counts with sample sizes and dates; name small samples small.
4. Pair perception with behaviour: repeat purchase, referral, price acceptance from own records.
5. Separate brand effects from price, product and seasonality where honestly possible.
6. Review on a rhythm matched to change speed; weekly brand tracking is noise worship.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Measurement plan: questions, sample, rhythm, owner
- Baseline report with counts and dates
- Perception-versus-behaviour reading
- Decision log linking measures to choices made

## Example

Unaided 'Friday counts' association rises across three quarterly samples of the same customer frame while aided recognition stays flat. The report credits the association work and refuses to claim sales causation it cannot show.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarks imported from other categories and countries
- Changing the questionnaire and comparing to last year anyway
- Percentages with no sample size underneath
- Claiming revenue causation from a perception shift alone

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
tools/analytics.py        tracker counts read back
tools/swipe.py            association rates per 100
shared/templates/output-receipt.md
```
