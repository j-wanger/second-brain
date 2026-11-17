---
name: An early-stop monitor pays only above its break-even
aliases: [stop-monitor break-even]
kind: tradeoff
parent: gate-only-when-checks-pay
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: spend-before-the-run, type: contrasts, why: "that idea warns against killing a live run to cold-restart it; this one prices abandoning a run with no restart"}
---
Applied to stopping a run on a predicted failure: it pays only when the execution it avoids exceeds the monitor's own cost plus the successes it wrongly kills.

## Implementations
- notes/items/arxiv-org-abs-2610-25525.md: StopLoss states this break-even inequality as the test a cheap early-stop monitor must pass, judged on offline replay
- notes/items/icml-cc-virtual-2026-80000.md: when grading is cheap and each agent run costly, run the stopping rule over agent replicates, not grading units, so a clear loser drops after a few runs (inferred)

## History
- 2026-11-17 f-b67: created (verifier b67, log 10509) as a child of gate-only-when-checks-pay: StopLoss's break-even condition is about abandoning runs, not the continue-versus-cold-restart claim of spend-before-the-run; StopLoss line moved here and self-called-impossible-stop-replayed attached
- 2026-11-17 b78: refined with CELEUS; statement unchanged
