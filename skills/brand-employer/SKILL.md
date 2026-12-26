---
name: brand-employer
description: Employer and internal branding: the promise to employees kept in hiring, onboarding and daily decisions. Use when external brand and internal reality diverge.
---

# brand-employer

Employer brand is what employees tell friends after a bad week. Campaigns cannot outrun the onboarding experience, the manager lottery or the layoff email.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Employee words: exit interviews, reviews, internal surveys the team owns
- Hiring funnel facts: where candidates drop and why
- Values as decision rules from brand-values
- Roles hardest to fill and what those candidates actually ask

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Collect employee perception before writing a single careers-page line.
2. Align the external promise with the internal decision rules; fix gaps or soften claims.
3. Show real work: team rituals, hard problems, honest constraints like on-call.
4. Give hiring managers proof stories with employee consent, not stock photography.
5. Measure offer-accept reasons and early attrition from own records.
6. Re-check after reorganisations; employer brand resets whether managed or not.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Employee perception baseline, quoted and dated
- Careers promise checked against internal reality
- Proof stories with consent
- Hiring measures from own records with owners

## Example

The careers page promised autonomy; exit interviews described approval chains for small purchases. The fix changed the approval rule first and the page second, in that order.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Careers pages describing a company employees do not recognise
- Stock-photo diversity the office does not contain
- Employer campaigns launched during unacknowledged layoffs
- Values posters where decision rules were needed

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
tools/detector.py         slop density in careers copy
shared/templates/output-receipt.md
```
