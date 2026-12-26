---
name: brand-values
description: Purpose and values translated into decisions: hiring, pricing, refunds, product trade-offs, with the cost named. Use when values feel like wall decoration.
---

# brand-values

Values that never cost anything are decoration. A value earns its place when it changes a decision the team would otherwise make for money, speed or comfort.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Decisions the team actually faces: refunds, pricing, hiring, roadmap, partners
- Stories where the team already paid a price for a principle
- Behaviour customers praise and behaviour they complain about, quoted
- Lines the team refuses to cross, and who enforces them

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Start from past costly decisions, not from a word list; the pattern is the real value set.
2. Write each value as a decision rule: when X conflicts with Y, we choose Y, and here is the cost.
3. Attach one observable behaviour and one forbidden behaviour to each value.
4. Cut values every competitor could claim without changing anything.
5. Name the owner who can invoke each value against a revenue decision.
6. Publish internally with examples; review after the next hard decision, not annually by rote.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three to five values as decision rules with costs named
- Observable and forbidden behaviours per value
- Past decisions that prove each value, dated
- Escalation owner for value-versus-revenue conflicts

## Example

'Honest counts' becomes: when a customer's count is wrong because of our import, we say so in the first message and fix it free, even when blaming their spreadsheet would be easier. The cost is named, so the value is real.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Values copied from a template that fit any company on earth
- Purpose statements about changing the world from a tool that reconciles stock
- Values nobody may invoke against a sales target
- Announcing values externally before living them internally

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
tools/detector.py         slop density in values copy
shared/templates/output-receipt.md
```
