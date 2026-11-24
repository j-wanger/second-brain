---
url: https://icml.cc/virtual/2026/68364
title: "ContinuityBench: A Framework and Taxonomy for Evaluating Agent Recovery from Interrupted State"
publisher: "ICML 2026"
published: "2026"
fetched: 2026-11-24
source_type: paper
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: ContinuityBench: A Framework and Taxonomy for Evaluating Agent Recovery from Interrupted State (ICML 2026, 2026).

## Items

### 1. finding: ContinuityBench interrupts tau-bench, AppWorld and TerminalBench runs at controlled points: interruption cut average task success from 41.7% to 28.0%, and a summary-only handoff beat summary plus full history in 11 of 18 settings.
url: https://icml.cc/virtual/2026/68364
> we find that interruption drops average task success from 41.7% to 28.0%.
> interrupts execution at controlled points
> h0 with no prior context, h1 with a structured summary, and h2 with summary plus full action history
> h1 outperforms h2 in 11 of 18 benchmark/model/interruption settings.
limits: Single author. Only the ICML virtual page was read (it links OpenReview id 3N3BzvoLbG, not an arXiv version). Resumes from the live environment state rather than a frozen repo.
decision: evaluation/9 (supports): A second source for scoring resumption beside uninterrupted success, extended beyond coding; it also shows richer handoff views are not monotonically better.
