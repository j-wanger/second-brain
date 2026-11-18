---
name: An early-stop monitor pays only above its break-even
aliases: [stop-monitor break-even]
kind: tradeoff
parent: deterministic-baseline-first
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: spend-before-the-run, type: contrasts, why: "that idea warns against killing a live run to cold-restart it; this one prices abandoning a run with no restart"}
merged_into: gate-only-when-checks-pay
---
Applied to stopping a run on a predicted failure: it pays only when the execution it avoids exceeds the monitor's own cost plus the successes it wrongly kills.

## Implementations
- notes/items/arxiv-org-abs-2610-25525.md: StopLoss states this break-even inequality as the test a cheap early-stop monitor must pass, judged on offline replay
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval halts eval runs once a prefix predicts pass or fail, for relative comparison during development; final scores still need full runs
- bound: notes/items/arxiv-org-abs-2609-02783.md: when a selection rests on a few discordant paired cells, a 3-6% wrong-label rate plus 1-2 pp bias can swamp a small variant effect (the note's inference)
- sources/repos/TIGER-AI-Lab__StopLoss.md: the project homepage states the inequality g > m + r and adds that a small monitor keeps m small

## History
- 2026-11-17 f-b67: created (verifier b67, log 10509) as a child of gate-only-when-checks-pay: StopLoss's break-even condition is about abandoning runs, not the continue-versus-cold-restart claim of spend-before-the-run; StopLoss line moved here and self-called-impossible-stop-replayed attached
- 2026-11-17 b78: refined with CELEUS; statement unchanged
- 2026-11-17 b77: refined with EarlyEval; four findings and four techniques attached; statement unchanged
- 2026-11-17 b77: bound line from EarlyEval added
- 2026-11-17 m-b75: merge repair; lines the union merge left inside duplicated History sections moved back under their section, History joined; content unchanged
- 2026-11-17 f-b78: verifier b78 (log 11927): CELEUS replicate-stopping line moved to sequential-test-trades-samples; it concerns where a sequential stop rule saves samples; statement unchanged
- 2026-11-17 b106: refined with the StopLoss repo; statement unchanged
- 2026-11-17 b132: refined with the EarlyEval repository; early-stop-saved-more-tokens-than-steps, stop-threshold-trades-cost-for-fidelity and failure-predictable-without-reference (evidence+) attached; statement unchanged
- 2026-11-18 f-b132: inphotoo__earlyeval line removed (verifier b132, log 18251): the same system is now an instance twice, and the added line states 'outcome shows early', not the break-even tradeoff
- 2026-11-18 f-b132: early-stop-saved-more-tokens-than-steps and failure-predictable-without-reference dropped as rivals of held findings from the same work (verifier b132, logs 18254, 18257); statement unchanged
- 2026-11-18 c: merged into gate-only-when-checks-pay: Same break-even rule: "pays only when the execution it avoids exceeds the monitor's own cost plus the successes it wrongly kills" is gate-only-when-checks-pay's "pays only when the expensive check costs much ... and the cheap checks separate correct from wrong work", with a run monitor as the cheap check.
