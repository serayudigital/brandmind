---
name: brand-asset
description: Brand asset management and rights: logo files, fonts, photography, licences, trademark usage, who may use what. Use when assets are scattered or misused.
---

# brand-asset

Assets are where brand value leaks quietly: wrong logo versions, unlicensed fonts, photography used past its licence. A register turns folklore into permission.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Asset inventory: logos, fonts, images, templates, domains, handles
- Licence terms and expiry dates for each asset
- Trademark registrations, classes and territories already held
- Partners and press who use the brand, and under what agreement

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Register every asset with owner, source, licence and expiry in one place.
2. Retire old versions visibly; one current file per job, named unambiguously.
3. Write usage rules partners can follow without a lawyer: clear space, colours, no stretching, no endorsement implied.
4. Calendar licence renewals and trademark deadlines with owners.
5. Audit public usage quarterly by hand; correct kindly, escalate only on refusal.
6. Flag legal questions for counsel; this skill organises, it does not clear rights.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Asset register with licences and expiries
- Current-version file set, old versions retired
- Partner usage rules in plain language
- Renewal calendar and audit rhythm

## Example

The register finds the headline font licensed for desktop only while it ships in the app, and three logo versions in partner decks. Both get fixed before they become letters from lawyers.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Logo files named final-v7-real.png circulating as truth
- Photography used past licence because nobody recorded the term
- Partners implying endorsement the brand never granted
- Treating a quick search as trademark clearance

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
tools/beats.py            asset register structure
tools/analytics.py        usage counts read back
shared/templates/output-receipt.md
```
