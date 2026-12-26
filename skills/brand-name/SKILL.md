---
name: brand-name
description: Naming with discipline: name families, say-it-once test, spelling, domain and trademark screening honesty, shortlist scoring. Use for companies, products and features.
---

# brand-name

A name is the hardest-working asset a brand owns: said on calls, typed from memory, searched half-remembered. Cleverness that fails the phone test is a tax paid forever.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Positioning and category words buyers already use
- Audience languages and places the name must survive
- Name families to explore: descriptive, coined, metaphor, founder, place
- Known collisions, domains and marks already ruled out

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Generate wide across families before judging; quantity first, taste second.
2. Run the say-it-once test: heard once, can a stranger spell and search it?
3. Screen shortlist for obvious collisions by hand; flag that legal clearance is a lawyer's job, never claimed here.
4. Check meaning and pronunciation in the audience's languages with native speakers, not guesses.
5. Score finalists on clarity, distinctiveness, sayability and room to grow; name the weakest.
6. Test finalists in sentences customers will actually say: 'we use ___ for counts'.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Shortlist by family with say-it-once results
- Collision screen notes, dated, with legal clearance flagged as outstanding
- Scored finalists with weakest component named
- Recommended name with the trade-off stated plainly

## Example

A coined name nobody can spell loses to a plain compound buyers repeat correctly after one hearing, even though the coined one won the internal vote. The score sheet shows why, so the argument ends with evidence.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Falling for a name that needs its spelling explained every time
- Claiming trademark clearance from a quick search
- Names that box the company into its first product
- Testing names only on the team that invented them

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
tools/hookscore.py        names ranked for sayability
tools/caption_linter.py   name and tagline checks
shared/templates/output-receipt.md
```
