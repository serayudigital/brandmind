---
name: brand-touchpoint
description: Brand experience across touchpoints: journey moments where the promise is kept or broken, from first search to invoice to cancellation. Use when marketing and experience disagree.
---

# brand-touchpoint

Customers do not experience departments; they experience one brand that either keeps its promise at the invoice and the error message, or does not. The weakest touchpoint writes the review.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Promise and association the brand claims to own
- Journey map with real artefacts: ads, site, onboarding, support, billing, cancellation
- Complaints and praise quoted by touchpoint
- Owners for each touchpoint and their constraints

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Walk the journey as a customer and collect the actual artefacts, not descriptions of them.
2. Score each touchpoint on promise kept, identity recognised and voice consistent.
3. Find the betrayal moments: where tone, price or effort contradicts the advertising.
4. Fix in order of customer pain times frequency, not internal convenience.
5. Give each touchpoint an owner and a review rhythm.
6. Re-walk after fixes; experience claims need fresh evidence.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Touchpoint scorecard with artefacts attached
- Betrayal moments ranked by pain and frequency
- Fix list with owners and dates
- Promise-versus-experience gap statement

## Example

The ad promises calm Friday counts; the invoice arrives with a surprise per-seat charge and legal tone. The scorecard ranks billing above a homepage refresh because that is where trust is actually spent.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Polishing the homepage while cancellation feels like a hostage negotiation
- Auditing intentions instead of artefacts customers receive
- Every touchpoint owned by everyone, therefore by nobody
- Experience fixes with no re-walk to verify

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
tools/analytics.py        touchpoint counts read back
tools/swipe.py            touchpoint variants ranked
shared/templates/output-receipt.md
```
