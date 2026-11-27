---
name: "In two studies, drawing parents from a varied pool beat greedy choice"
aliases: [no-archive ablation]
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
---
In two studies, drawing parents from a varied pool beat greedy choice: an archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine ablations; Polyglot 38.0% vs 14.0% (no archive) and 30.0% (greedy); three Polyglot runs gave 40.7% mean, SD 2.3
- conflicts with: dgm-best-agent-did-not-beat-start, best-of-archive-climbs-on-noise (about seven points of noise in best-of-archive scores)
- notes/items/arxiv-org-abs-2507-19457.md: GEPA aggregate gain over six tasks with Pareto selection vs always-best (+6.05%) and beam search (+5.11%)
- notes/items/gh-jennyzzt-dgm.md: DGM repo study: SWE-bench Verified 20.0% to 50.0%, Polyglot 14.2% to 30.7%; each task runs once; one SWE-bench run cost about USD 22,000

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from GEPA; statement widened to carry its numbers
- 2026-11-16 f6: conflicting replication findings linked (verifier b6)
- 2026-11-16 b21: Sources line from the DGM repo; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
