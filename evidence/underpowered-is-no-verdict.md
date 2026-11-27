---
name: "Report an inconclusive result apart from a rejection"
aliases: [minimum detectable effect beside each verdict]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Where sensitivity matters, report the minimum detectable effect; keep inconclusive results apart from rejections and never veto results by retrospective power alone.

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: proposed by the note author after Card et al.; untested
- notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: the note's arithmetic: with an exact two-sided sign test at alpha 0.05, fewer than 6 discordant cells can never reach significance (5 of 5 gives p = 0.0625), so print the smallest detectable margin before spending; CLT errors and t-tests do not fit tens of items
- notes/items/arxiv-org-abs-2608-13867.md: codeprobe refuses a verdict below 3 shared tasks and drops infrastructure casualties instead of scoring them 0.0
- notes/items/arxiv-org-abs-2610-04433.md: exact_power() treats the discordant count as binomial; under 6 discordant cells the exact test cannot reject
- notes/items/gh-skillberry-ai-cap-evolve.md: the gate returns indecisive when coverage is low and prints the resolvable effect (2 SE) before the delta
- notes/items/gh-cryer-agent-eval.md: no power report beside the gate verdict
- conflicts with: verdict-from-p-mde-as-design

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-16 b15: Sources line from Anthropic's statistical-evals post
- 2026-11-16 b18: Sources line from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: Sources line from What Does a Harness Buy?; statement unchanged
- 2026-11-16 f-b18: Holm mention moved from the codeprobe Sources line to holm-across-round-comparisons (verifier b18)
- 2026-11-16 b23: Sources line from cap-evolve; statement unchanged
- 2026-11-16 b68: Sources line from agent-eval
- 2026-11-18 b153: conflicts line added; the agentstats repo calls an underpowered verdict from the observed effect the post-hoc power fallacy
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md) (shortened to fit the body cap; accepted by the reviewer); Atlas recording at the evaluation theme closeout.
