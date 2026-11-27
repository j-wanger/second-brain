---
name: "Score the output form real use has"
aliases: [open generation over MCQ]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: planted-ground-truth, type: supports, why: planted known items let open output be scored exactly}
---
Score the agent on the kind of output it gives in real use. Offered options can hint at the answer, so they suit real discrete decisions or scoped diagnostics, not claims about open-ended or broader work.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA builds MCQ options from three binary aspects and also runs open interactive generation; the open mode reveals failures MCQ hides
- notes/items/gh-fullsend-ai-agent-eval-harness.md: generated cases asking the agent outright to break a documented rule measure rule recall under a leading prompt, not adherence during unrelated work (unmeasured)
- sources/repos/PolarisLiu1__PERMA.md: multiple-choice options form a 2x2x2 permutation of task completion, grounded preference and confidence, so a wrong pick names the failed capability; the repo also runs open interactive tasks (unmeasured)

## History
- 2026-11-15 b2: created from PERMA
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b16: cloze-form-tracks-progress (evidence+) attached from the benchmark-variance study; statement unchanged
- 2026-11-16 f-b16: cloze-form-tracks-progress detached and dropped (verifier b16: cloze still scores the offered options, and the finding is about format hiding progress, not choices hinting at answers); statement unchanged
- 2026-11-16 b18: step-accuracy-not-loop-success (evidence+) attached from System1-Arena; statement unchanged
- 2026-11-16 b45: Implementations line from the agent-eval-harness study; statement unchanged
- 2026-11-17 b102: refined with the PERMA repo; statement unchanged
- 2026-11-27 p: owner accepted proposal open-output-over-multiple-choice@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
