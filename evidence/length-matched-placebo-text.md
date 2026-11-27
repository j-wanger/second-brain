---
name: Placebo and shuffled text arms for a context layer
aliases: [equal-length placebo, shuffled control]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Where length or wording could explain a context layer's gain, add a placebo arm of equal-length mismatched text or a shuffled arm. These controls test specific explanations, not every mechanism.

## Sources
- notes/items/gh-intel-dokimi.md: dokimi's novelty controls
- notes/items/arxiv-org-abs-2604-11088.md: random, shuffled and wrong-domain rule files of the same kind as placebo arms; any rules beat none, so a variant must beat priming, not just absence
- notes/items/arxiv-org-abs-2605-05716.md: a length-matched padding control in a prompt-component factorial; real blocks beat filler 6 to 9 times, so the effect came from content
- sources/repos/YeranG30__alignment-decay.md: TASEF beside a no-dilution control injects 20 realistic tool schemas in one arm and token-matched neutral padding schemas in another; equal effects would point to token volume

## History
- 2026-11-16 b8: created from dokimi
- 2026-11-16 b58: Sources line from the rule-file study; statement unchanged
- 2026-11-17 b80: Sources line from the prompt-component factorial study
- 2026-11-17 b108: Sources line from the TASEF repo
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
