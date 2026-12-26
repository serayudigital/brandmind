---
name: brand-tagline
description: Taglines and straplines that carry the position in one breath: promise shape, length, what it never claims, tested in context. Use after positioning, before identity lockup.
---

# brand-tagline

A tagline is the position compressed until it can travel alone: on a van, a footer, a conference badge. If it needs the pitch deck to make sense, it is a caption, not a tagline.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/positioning.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Positioning statement and association to own
- Surfaces it must survive: logo lockup, footer, signage, spoken intro
- Words buyers use for the outcome, quoted
- Claims the brand must never make

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write by family: outcome, audience, method, enemy, plain descriptor.
2. Cut every line a competitor could sign without changing a word.
3. Test at lockup size and spoken aloud; rhythm is a feature.
4. Check the promise against delivery: the tagline is a debt the experience must pay.
5. Rank with tools/hookscore.py, then read the top three in full context.
6. Keep one line; a tagline with an alternate is two half-taglines.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Tagline shortlist by family, ranked
- Winner tested in lockup, footer and spoken intro
- Promise-versus-delivery check with limits named
- Rejected lines with reasons, kept for the record

## Example

'Counts reconciled by Friday' beats 'Intelligent inventory, reimagined' because a buyer can check Friday, repeat it to a colleague, and no competitor promising real-time sync would sign it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Taglines that are category descriptions in a fancy font
- Promising outcomes the product only sometimes delivers
- Puns that die in the audience's second language
- Changing the tagline with every campaign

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
tools/hookscore.py        taglines ranked as promises
tools/caption_linter.py   length and claim checks
shared/templates/output-receipt.md
```
