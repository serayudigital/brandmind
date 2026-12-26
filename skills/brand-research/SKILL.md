---
name: brand-research
description: Brand perception research from the team's own customers, support queue, reviews and sales calls: what people actually associate, misremember and repeat. Use before strategy, naming and rebranding.
---

# brand-research

A brand is what people repeat when the team is not in the room. Research that starts from the deck instead of from those repetitions measures the team's intentions, not the brand.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `brand-core` instead of writing around the gap.

## Inputs

- Customers, lost prospects and churned accounts, with segment and outcome
- Verbatim words from support, reviews, calls and search queries the team owns
- Current name, tagline, identity and where each is actually seen
- Associations the team hopes for, and ones it fears, stated plainly

If a required input is missing, ask for it in one batched question.
Do not invent a number, a customer, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Collect unaided associations first: ask what comes to mind before showing any asset or prompt.
2. Count repeated words and stories by segment; quote them, do not paraphrase them into strategy-speak.
3. Separate intended perception, actual perception and the gap, each with its evidence and date.
4. Name misattributions: competitor features, prices or promises people assign to this brand.
5. Mark thin evidence thin; a workshop opinion is not a finding.
6. Hand brand-strategy a perception baseline it must respect or deliberately move.

## Output

Return the BrandMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Perception baseline: associations counted, quoted and dated
- Gap table: intended versus actual, with the cost of each gap
- Misattribution list with where the confusion likely starts
- Segments that perceive the brand differently, and why

## Example

Customers repeat 'the Friday reconciliation people' and never the official tagline about intelligent operations. The baseline keeps the Friday association as an asset to build on instead of a phrase to correct.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Asking leading questions that plant the desired answer
- Treating social listening volume as perception without reading a word
- Averaging segments that perceive opposite things into one mushy middle
- Researching competitors' private data or scraping reviews at scale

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
tools/analytics.py        perception counts read back
tools/trend_analyzer.py   association opportunities ranked
shared/templates/output-receipt.md
```
