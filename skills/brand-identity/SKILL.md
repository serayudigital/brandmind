---
name: brand-identity
description: Visual identity brief and direction: logo job, colour, type, imagery and distinctive assets, accessibility checked, brief a designer can execute. Use before commissioning design.
---

# brand-identity

Identity is a recognition system, not a logo contest. Its job is to be spotted, remembered and attributed correctly at the sizes and speeds customers actually meet it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Positioning, association to own and category-code map
- Surfaces and sizes: favicon, app icon, signage, packaging, slides
- Existing equity worth keeping: colours, shapes, characters customers know
- Accessibility needs: contrast, colour-vision, print and motion limits

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the brief around jobs: recognised at 16 pixels, attributed without the name, distinct on the shelf.
2. Define distinctive assets beyond the logo: colour, shape, type voice, imagery habit, sound if any.
3. Set colour roles with contrast pairs that pass accessibility checks, not just brand preference.
4. Specify type for headlines, body and data; licensing checked before love sets in.
5. Ban directions that copy a competitor or borrow another brand's equity.
6. Judge concepts in context mockups at real sizes, never as isolated logo sheets.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Identity brief: jobs, surfaces, constraints, bans
- Distinctive-asset list with the role of each
- Colour and type system with contrast pairs
- Concept judging sheet scored in context

## Example

The brief asks for a mark readable as a favicon and a colour the blue shelf does not own, with the Friday-check shape as the repeatable asset. Concepts are judged on a phone home screen and a warehouse label, not on a presentation board.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Logo-first thinking with no system around it
- Colours chosen on a calibrated monitor that fail on cheap screens and print
- Identity that imitates the leader and inherits their confusion
- Redesigning away equity customers already use to find you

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
tools/beats.py            identity brief structure
tools/content_scorer.py   seven-dimension score
shared/templates/output-receipt.md
```
