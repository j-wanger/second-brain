---
name: Retrieval metrics rose far more than end-to-end reward
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
On 370 paired tasks a retrieval server raised Precision@10 from 0.095 to 0.313 and Recall@10 from 0.120 to 0.272, but end-to-end reward moved only +0.0349: retrieval quality and task success gave different accounts of one tool.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: the monograph's own benchmark; the bootstrap treated tasks from 46 repositories as independent, so the interval likely understates uncertainty; same reward result as search-arm-confounded-small-gain
- sources/repos/sourcegraph__CodeScaleBench.md: TECHNICAL_REPORT.md; the correlation rests on only 2 tasks with both retrieval sides, and the numbers were corrected after a path-normalization error

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
- 2026-11-18 m-b155: merged retrieval-gain-did-not-track-reward (b157, the same CodeScaleBench retrieval-versus-reward result from the benchmark's own report); its Sources line moved here; statement unchanged
