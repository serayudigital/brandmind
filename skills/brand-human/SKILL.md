---
name: brand-human
description: The human pass for brand copy: cut AI fingerprint and corporate slop, restore specific facts and the brand's own voice. Use on any draft before it ships.
---

# brand-human

Brand copy fails in a recognisable accent: elevated, seamless, passionate about excellence. The human pass trades that accent for facts only this brand could state.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Draft copy and the situation it serves
- Voice principles and never-say lines from brand memory
- Facts available: numbers owned, stories consented, limits real
- Audience words for the problem, quoted

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py; note slop density and flat rhythm.
2. Cut throat-clearing and replace adjectives with checkable facts.
3. Restore audience words where the draft uses category jargon.
4. Read aloud; sentences nobody would say get rewritten until somebody would.
5. Refuse to polish drafts carrying fake proof or guaranteed outcomes; those need deletion.
6. Re-score with tools/content_scorer.py and fix the weakest component.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Revised draft in brand voice
- Slop edits listed with reasons
- Facts restored and claims removed, named
- Score before and after with weakest component

## Example

'We leverage seamless solutions to elevate your inventory journey' becomes 'Counts across two warehouses, reconciled by Friday. Returns still need a manual check.' Shorter, checkable, and only this brand would say the second sentence.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Polishing slop into smoother slop
- Removing the limits that made the copy trustworthy
- Voice pass that makes every brand sound like the same friendly robot
- Keeping invented proof because it reads well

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
tools/detector.py         slop density and rhythm
tools/humanizer.py        the fingerprint pass
shared/templates/output-receipt.md
```
