# Theme writing (v3, 2026-11-19)

A theme is the top layer of the brain: one discipline (for example context engineering or agent memory). Each idea names its own theme in its frontmatter (`theme:`); definitions and boundary rules are in `review/themes/theme-definitions.md`. A theme's reading is what the owner uses to understand the subject and what agents use to align with his thinking: **a strategy, not an evidence review.** The evidence lives in the graph; every [[slug]] in the reading links to it in the Atlas, so the reading never needs to restate counts or study details.

Why v3: an intent review of v2 (review/themes/astra/, 2026-11-19) found the readings accurate but drifting into evidence inventories (finding counts, repeated caveats), weak on where being wrong is costly, and silent on what to try next. v3 keeps accuracy and restores the strategy.

## Input
- `review/themes/<theme>-pack.md`: every live idea of this theme, grouped by problem hub, with statement, signed or not, relations, evidence, and which project features cite it.
- `themes/map.md`: which theme owns which decision, the handoffs between themes, and how cross-theme conflicts resolve. Stay inside your theme's decisions; point to the owning theme for the rest.
- `review/themes/astra/INTENTS.md`: what the readings are for (the owner's purpose, his four questions, his cost-of-error reasoning).
Read any concept or evidence file in full when the pack is not enough.

## Output: `themes/<theme>.md`
```
---
name: <2-4 words>
status: proposed            # the owner signs off in the Atlas; never write "agreed"
---
<Stance: one paragraph, at most 80 words. The theme's position in plain words: what to do by default and why. No finding counts, no citations needed here.>

## Strategy
<700-1200 words. 4 to 7 ### decisions a builder makes, in the order they make them, each phrased as the decision ("What to keep loaded", "When to retrieve"). Under each, in this order:
  **Default:** the recommended choice, citing the idea(s) [[slug]] that carry it.
  **Why:** the failure it prevents, in one or two sentences.
  **Changes when:** the condition that changes the choice, and at most one decisive exception, cited.
No finding counts ("12 for, 3 against"), no lists of studies, no repeated caveats. One number only where it changes a decision.>

## Where being wrong costs most
<100-250 words. Rank the decisions above by the cost of getting them wrong: which mistakes are expensive, silent or irreversible (spend attention, checks and human review there), and which are cheap and reversible (default and move on). Cite the ideas or findings that show the cost.>

## What to try next
<100-250 words. Three to five concrete trials, ordered by expected value: what to test, against what, and what result would change the default. Draw them from contested ideas, open gaps in the store, and project gaps. Each names the idea it would settle.>

## Tensions and open questions
<At most 350 words. Only choices that would change a design: where ideas pull against each other, where a default rests on thin or contested evidence, and decisions the store cannot make yet. One line each; link, do not re-argue.>

## Where our projects stand
<For each consumer project in the pack: which decisions it meets and its gaps, from the features' status and how. Project names are allowed only in this section. At most 300 words.>

## History
- <date> t3: written from the pack (v3 format)
```

## Rules
- Every **signed** idea of this theme is cited at least once, and what you say about it matches its signed statement. Lint checks the citations.
- Unsigned ideas: cite where they carry a decision; you need not cite all.
- Never state an idea more strongly than its statement. An idea with findings against it is a default, not a law: say the condition that limits it ("Changes when") or point to Tensions. A link to the limiting finding is enough; do not count findings.
- Every claim comes from an idea or evidence item, cited, or from the owner's stated intents. Do not add advice of your own; if a decision needs something the store lacks, put it under open questions or What to try next.
- No finding counts anywhere in the reading (lint checks "N findings", "N for", "N against").
- Plain English, short sentences, defined terms. No project or person names outside "Where our projects stand".
- Cite with [[slug]] only for live ideas or evidence items (lint checks).
- Write only your theme file. Do not run git.

## The map (`themes/map.md`)
One page above the seven, at most 900 words: the cost-of-error lens that runs through all themes (from the owner's intents and the ideas that carry it), a table of which theme owns which decision, the handoffs between themes, how each known cross-theme conflict resolves (citing the ideas that decide it, or marked open), and topics no theme covers yet. Same citation and naming rules as a theme. It has frontmatter `name`, `status: proposed` and a History section.
