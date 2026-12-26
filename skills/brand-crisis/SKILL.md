---
name: brand-crisis
description: Reputation crisis response: facts first, accountability, one voice, update rhythm, repair over spin. Use when trust is actively being lost.
---

# brand-crisis

In a crisis the brand is what it does in the first hours and the following weeks. Spin buys a quieter day and a longer memory; repair is slower and is the only thing that works.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Verified facts, unknowns and who is checking them
- Who is harmed, how, and what they need first
- Decision owner and single spokesperson
- Channels where the story is actually spreading

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Stop scheduled promotion that would read as oblivious; silence is also a message, choose it deliberately.
2. Publish what is known, what is not, and when the next update comes; keep that appointment.
3. Apologise for the specific harm without conditional language when the fault is the brand's.
4. Put remedy before reputation: refunds, fixes, safety steps with dates.
5. One voice across channels; employees briefed before they improvise.
6. After the acute phase, publish what changed so it cannot recur, then measure trust recovery.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Holding statement with facts, unknowns and next update time
- Remedy plan with owners and dates
- Spokesperson and channel plan
- Post-crisis change report outline

## Example

When an import bug double-counted returns, the first post named the bug, the affected dates and the free recheck, before any statement about commitment to quality. The remedy travelled further than the apology.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- 'Mistakes were made' with no owner, harm or remedy
- Deleting criticism and calling it moderation
- Blaming customers in the first response
- Promising it can never happen again before knowing why it happened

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
tools/caption_linter.py   statement checks, disclosure mode
tools/content_scorer.py   crisis draft score
shared/templates/output-receipt.md
```
