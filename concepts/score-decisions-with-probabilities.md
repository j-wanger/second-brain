---
name: Score an agent's discrete decisions by their probabilities, not only the pick
aliases: [typed decision questions, calibrated decision scoring]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "open-output-over-multiple-choice", type: "contrasts", why: "that one scores the output form real use has; here sub-decisions that are discrete choices in real use are posed as options, scored with their probabilities"}
---
Where an agent's discrete sub-decisions matter, one option poses them as typed questions answered with probabilities over the options and compares models on accuracy and calibration. Probability output is not required for every agent.

## Implementations
- sources/repos/TianyuCodings__S1-Arena.md: S1-Arena poses sub-decisions (next tool, task finished) as typed questions every model answers with a probability distribution, scored by accuracy and Brier score (unmeasured as a design)
- sources/repos/getzep__graphiti.md: only the two dedupe decisions go to a decision model answering with probabilities (duplicate at 0.7, contradiction at 0.8); generation stays on a general LLM (unmeasured)

## History
- 2026-11-17 f-b106: created (verifier b106, log 15188): S1-Arena's typed-decision item moved from answers-code-reads-go-through-typed-tools; no idea held scoring decisions by their probabilities
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md); relation why (to open-output-over-multiple-choice) revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
