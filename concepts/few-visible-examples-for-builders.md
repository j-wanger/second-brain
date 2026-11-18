---
name: A builder agent needs a couple of visible examples, not many
aliases: [visible example count, dev case count, how many examples to show a builder]
kind: tradeoff
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: refine-to-green-overfits, type: contrasts, why: "visible cases a builder loops on are what it overfits, yet with none at all it scores far lower; the count is a setting to measure, not to maximize"}
status: dropped
demoted_to: few-visible-examples-for-builders
---
In one study (three runs per cell, large spread), a builder agent scored far higher with two visible example cases than none; four were no better and one task fell.

## Implementations
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE varies the visible dev cases a builder sees (0, 2, 4) and grades the delivery on held-out cases; the note reads more as not better past two (inferred from n=3)

## History
- 2026-11-16 f-b52: created (verifier b52, log 7824): no idea covered how many visible examples to give a builder, so more-visible-cases-no-better is re-homed here from refine-to-green-overfits instead of attached to the nearest idea
- 2026-11-16 f-fix-b55: statement hedged to the source's caveat, one study, three runs per cell with large spread (verifier fix-b55, log 8964)
- 2026-11-17 b108: Implementations line from the AgentSWE repo
- 2026-11-17 f-b108: AgentSWE repo line removed (verifier b108, log 15381): the repo passage neither varies nor argues the count of visible cases; it is the steer-on-visible, score-on-hidden design, now a Sources line on steer-on-visible-score-on-hidden; statement unchanged
- 2026-11-18 c: demoted to finding few-visible-examples-for-builders on self-correction-needs-external-signal: 'In one study (three runs per cell)... two visible example cases than none' is a measured result; it supports 'the outside check... also picks what it learns from. Without one it gets worse'.
