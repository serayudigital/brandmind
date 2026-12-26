---
name: brand-voice
description: Tone of voice that survives many writers: principles, do and do-not examples, voice by situation, machine-readable never-say lines. Use before content scales.
---

# brand-voice

Voice is how the brand sounds when it is selling, apologising, onboarding and saying no. Principles without examples produce five writers with five brands.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Positioning and audience words, quoted
- Situations: sales page, error message, apology, invoice, support reply
- Phrases the team loves and phrases that must never appear
- Writers and tools that will produce copy, including AI

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write three voice principles as trade-offs: plain over clever, specific over grand, calm over urgent.
2. Give before-and-after examples per situation, especially apology and refusal.
3. List words we use because buyers use them, and words we never use with reasons.
4. Set the machine-readable Never say and Always disclose lines the tools enforce.
5. Test the guide by having two writers rewrite the same paragraph; divergence shows the gaps.
6. Review quarterly against real shipped copy, not intentions.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Voice principles as trade-offs with examples
- Situation table: selling, onboarding, error, apology, refusal
- Use and never-use word lists with reasons
- Machine-readable lines for the tools

## Example

The apology example rewrites 'We regret any inconvenience' into 'Our import double-counted your returns on Tuesday. We fixed it and rechecked March.' Same facts, one sounds like a brand that can be trusted with counts.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Voice adjectives with no examples: friendly, bold, human
- One voice for marketing and a legal robot for apologies
- Banning words without saying what to write instead
- Voice guides nobody opens because they live outside the workflow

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
