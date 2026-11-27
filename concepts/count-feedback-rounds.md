---
name: "Count feedback rounds where effort matters"
aliases: [turns to success, first-try success]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: planted-ground-truth, type: overlaps, why: "shared: a simulated user corrects the agent turn by turn; differs: this counts rounds, that one scores how each requirement surfaced (via hidden-requirement-status)"}
  - {to: feedback-names-the-failure, type: supports, why: rounds needed measures how usable each piece of feedback is}
  - {to: score-final-state, type: overlaps, why: "shared: a final pass hides a costly path to it; differs: this one counts correction rounds, that one per-step delivery and breakage"}
  - {to: score-process-from-the-log, type: overlaps, why: "shared: a final pass hides how costly the path to it was; differs: this counts correction rounds with a user, that scores waste and loops read from the agent's own log"}
---
Where effort matters, count the correction rounds an agent needs, keeping failed and unfinished attempts, not only whether it ends correct. A final pass hides costly back-and-forth, but fewer rounds alone do not prove better work.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA runs the agent against a simulated user that corrects it or stops, capped at 10 turns, and reports success at turn 1 and by turn 2
- sources/repos/cn-eveer__Agentic-PRs-Analysis.md: the study concludes PR outcomes alone are unreliable indicators of agent performance and reads review comments, CI, commit history and authorship around each outcome (unmeasured)

## History
- 2026-11-15 b2: created from PERMA
- 2026-11-15 b3: overlap added to hidden-requirement-status (pi-Bench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b12: retry-with-test-output-gain (evidence+) attached; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code team's code review post; statement unchanged
- 2026-11-16 b44: slow-lanes-had-more-build-starts (evidence+) attached from the Meta code review note; statement unchanged
- 2026-11-16 b51: refined with the reasoning-effort study; higher-effort-raised-first-try-perfect, mean-score-hid-first-try-gain (evidence+) and first-try-repair-rubric (technique) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 f-b51: app-build study Implementations line removed (verifier b51, log 7718): the technique first-try-repair-rubric already carries it; statement unchanged
- 2026-11-17 b76: overlaps relation to score-process-from-the-log added; statement unchanged
- 2026-11-17 b83: re-review-on-every-fix-redundant (evidence+) and feedback-only-on-new-failures (technique) attached from the Beko case study; statement unchanged
- 2026-11-17 f-b113: overlaps relation to strict-pass-beside-final-pass, the reciprocal of its partial (verifier b113, log 15931); statement unchanged
- 2026-11-17 b119: refined with the Agentic-PRs-Analysis replication package; statement unchanged
- 2026-11-27 p: owner accepted proposal count-feedback-rounds@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
