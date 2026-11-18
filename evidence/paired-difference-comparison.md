---
name: Compare two systems on per-item paired differences
aliases: [paired differences, paired SE]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Score both systems on the same items and take the interval of the per-item difference, not of each score apart. When both find the same items easy, the interval narrows for free. Report difference, its error, interval and correlation.

## Sources
- notes/items/arxiv-org-abs-2411-00640.md: Adding Error Bars to Evals, Section 4.2 and Equation 8; paired variance drops by 2 Cov(x_A, x_B)/n
- notes/items/gh-intel-dokimi.md: dokimi runs one question set with and without one context layer, grades both the same way and reports the paired delta per model, with Holm or BH correction across arms sharing one baseline
- notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: the post's summary: frontier models correlate 0.3 to 0.7 per question, so pairing shrinks the error a lot
- notes/items/arxiv-org-abs-2602-07150.md: the note prefers a paired test on shared items over its paper's unpaired test on per-run means, needing fewer runs (unmeasured)
- sources/repos/vercel-labs__durable-harness.md: median per-round difference from a native baseline (unmeasured)

## History
- 2026-11-16 b4: created from Adding Error Bars to Evals
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
- 2026-11-16 b15: Sources line from Anthropic's statistical-evals post
- 2026-11-16 b16: Sources line from the benchmark-nondeterminism study; statement unchanged
- 2026-11-16 b17: On Randomness in Agentic Evals added to the 2410-03492 Sources line (body at cap); statement unchanged
- 2026-11-16 f-b16: benchmark-nondeterminism study removed from the shared Sources line (verifier b16: the note prefers an exact sign test, not an interval on per-item differences; not moved to discordant-items-test, whose body is at the 150-word cap, and the preference is unmeasured); statement unchanged
- 2026-11-17 b131: Sources line from the onlycodes repo study
- 2026-11-18 f-b131: hyang0129__onlycodes line moved to small-gaps-need-intervals (verifier b131, log 18177): the repo runs a paired Wilcoxon test whose point is the unit of inference, not an interval on the per-item difference, so it is an instance of the idea, not this technique
- 2026-11-18 b162: Sources line from the durable-harness repo study; statement unchanged
