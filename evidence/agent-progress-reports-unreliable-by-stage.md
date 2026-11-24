---
name: "Almost every deployed model tested reported progress reliably at some task stages and not others; on τ2-bench, missing done markers ended more sessions than premature ones"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Almost every deployed model tested reported progress reliably at some task stages and unreliably at others; on τ2-bench, a completion-marker gate stopped prematurely on 1.6% of marker trajectories and on a missing marker on 22.7%.

## Sources
- sources/web/arxiv-2609-08589.md: τ2-bench plus the StageIF testbed; results tied to model-and-serving bundles; the 1.6% and 22.7% describe how sessions ended and do not decompose the task-success difference causally; authors: frameworks should not control task flow on state reports alone

## History
- 2026-11-24 b186: created from the Unreliable Progress Bar study
- 2026-11-24 f-b186: verifier b186: name keeps the source's 'almost every' and 'tested' instead of claiming it for all deployed models; statement and attach unchanged
