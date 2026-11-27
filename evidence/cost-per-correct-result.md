---
name: Divide spend by verified correct results, not attempts
aliases: [effectiveness-aware cost]
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Cost per correct result, total spend over correct fixes rather than attempts or passes, keeps cheap wrong passes from looking efficient. It is one useful measure, with failed work visible, not a required metric.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 5; the paper's own cost text and table disagree
- notes/items/arxiv-org-abs-2607-12161.md: cost per successful execution, total billed cost over successes, with billed cost priced from uncached input, cache writes, cache reads and output
- sources/repos/integrallis__act-context.md: cost reported as tokens per resolve, total context tokens over instances resolved, not resolve rate over mean tokens, which rewards shrinking context on instances never solved

## History
- 2026-11-16 b9: created from SWE-Bench+
- 2026-11-16 b9: also attached to cost-beside-accuracy (created from AI Agents That Matter)
- 2026-11-16 f-b9: check-the-scoring-instrument link removed (verifier b9: choosing the cost denominator is a metric design choice, not scoring code failing silently); attached only to cost-beside-accuracy
- 2026-11-16 b18: Sources line from Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-18 f-b132: integrallis__act-context line moved here from cost-beside-accuracy (verifier b132, log 18261): tokens per resolve is the technique's spend divided by correct results, so a Sources line on cost-per-correct-result, not an Implementations line on its parent
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
