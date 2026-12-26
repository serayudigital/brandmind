---
name: brand-experiment
description: Brand experiments: testing names, taglines, identity directions and messages with honest samples and pre-written decision rules. Use before committing to a direction.
---

# brand-experiment

Preference votes measure taste; brand tests measure memory and attribution. The test that matters is whether strangers remember, repeat and correctly assign the brand later.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/voice.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Candidate directions and the decision they inform
- Audience sample the team can honestly reach
- Decision rule written before results arrive
- Baseline: current brand performance on the same test

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Test memory after delay, not applause in the room: show, distract, ask later.
2. Test attribution: which company was that, among competitor foils?
3. Test sayability and spelling for names under phone conditions.
4. Keep samples honest: counts, dates, who was asked and who was not.
5. Apply the pre-written decision rule even when the favourite loses.
6. Record losers and reasons so the argument is not rerun quarterly.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment design with decision rule
- Memory, attribution and sayability results with counts
- Recommendation following the rule, weakest point named
- Losers archived with reasons

## Example

The team's favourite coined name wins the beauty vote and loses the phone test: half the sample spells it two ways. The pre-written rule sends the plain compound forward without a second meeting.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Testing only on employees who know the strategy
- Immediate preference treated as memory
- Decision rules rewritten after results disappoint
- Samples of twelve reported as percentages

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
tools/swipe.py            test variants ranked
tools/hookscore.py        candidates ranked
shared/templates/output-receipt.md
```
