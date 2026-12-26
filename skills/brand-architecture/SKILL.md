---
name: brand-architecture
description: Brand architecture for products, features and sub-brands: branded house, house of brands or endorsed, with naming rules that survive growth. Use before launching a second product.
---

# brand-architecture

Architecture is the filing system customers use to remember what belongs to whom. Decided late, it becomes a drawer of unrelated names each paying full price for recognition.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Current products, features and planned launches with audiences
- How much trust each offer borrows from or lends to the parent
- Audiences that overlap and audiences that must never meet
- Legal, domain and trademark constraints already known

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Decide the model per offer: masterbrand-led, endorsed, or standalone, with the reason written.
2. Write naming rules: prefixes, descriptors, what gets a name and what stays a feature.
3. Define endorsement lockups: how the parent appears, size, placement, when it disappears.
4. Plan migration paths for names that will be retired, including customer communication.
5. Stress-test with the next three plausible launches; rules that break are rewritten now.
6. Record the decision and its cost; architecture changes are rebrands, not renames.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Architecture model per offer with reasons
- Naming rules and descriptor system
- Endorsement and lockup rules
- Retirement and migration path for legacy names

## Example

The reconciliation tool keeps the masterbrand name plus a plain descriptor, the free checklist is endorsed lightly, and the experimental consumer app stands alone so its failures cannot spend the parent's trust.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Naming every feature like a product until nothing stands out
- Standalone brands for offers that need the parent's trust to sell
- Architecture decided by internal org chart instead of customer memory
- Renaming products quarterly and billing customers for the confusion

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
tools/beats.py            architecture brief structure
tools/content_scorer.py   seven-dimension score
shared/templates/output-receipt.md
```
