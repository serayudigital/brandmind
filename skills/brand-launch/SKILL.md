---
name: brand-launch
description: Brand launch and rollout: internal first, customer communication, asset swap sequence, old-brand retirement. Use for new brands and major identity changes.
---

# brand-launch

A launch is a change-management project wearing a party hat. Customers need to find the same company tomorrow; employees need answers before the announcement, not after.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- What is changing, what is not, and why, in one honest paragraph
- Every surface carrying the old brand, inventoried
- Audiences by risk: customers, partners, employees, press, regulators
- Dates that cannot move: contracts, packaging, signage, filings

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Brief employees first with questions they will actually be asked.
2. Sequence the swap: digital surfaces, documents, packaging, signage, legal names.
3. Write customer communication that answers 'what changes for me' before celebrating.
4. Keep old domains, emails and redirects alive on a published schedule.
5. Prepare the confusion log: misdirected mail, wrong-name mentions, support questions.
6. Measure recognition and misattribution after launch against the baseline.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rollout sequence with owners and dates
- Internal briefing and customer communication drafts
- Old-brand retirement schedule with redirects
- Post-launch recognition check plan

## Example

Support scripts and invoice templates change the same morning as the homepage, and the old domain redirects for a year. Customers hear what stays identical - price, data, people - before they hear the new name.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Announcing externally before support can answer questions
- New logo on the site, old name on invoices for months
- Launch copy about the company's feelings instead of customer impact
- Killing old domains and emails on launch day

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
tools/beats.py            launch brief structure
tools/caption_linter.py   announcement checks
shared/templates/output-receipt.md
```
