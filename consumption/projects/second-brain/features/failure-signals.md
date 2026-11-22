---
type: feature
name: "Failure signals from real use"
project: second-brain
status: built
implemented_in: ["scripts/signals.py", "scripts/batch.py"]
governed_by:
  - {concept: close-the-production-loop, status: partial, how: "Rework (verifier wrong verdicts, git reverts), escaped defects (a later batch correcting an earlier one's work, by its 'verifier bN' citation) and signed statements changed without an accepted proposal (from git history, not agent-written log lines: each commit to an idea file is compared with the sign-offs dated before it, from every committed version of agreed.json; an acceptance excuses only later edits; planted edit caught, and the two known b25 rewordings found) are captured from records the work already leaves, after every batch close and fix. Classes escalate from note to trial candidate on a second independent batch; a class already established is a trial candidate only while its rate over the last 5 judged batches is above its baseline (Wilson bounds; owner accepted 2026-11-21); ranked trial first, then by cost level. Uncertainty is not measured, so ranking is by level and batch count only; the owner's session corrections and other projects are not captured.", check: "./sb signals"}
  - {concept: no-silent-failure, status: met, how: "The digest records when capture last ran and what each source returned; an unreadable source is an error and fails batch close or fix, not zero signals. A SessionStart hook (scripts/session_signals.py) runs capture when it has not run for 7 days and shows the owner anomalies, errors, or a capture that could not run (failure path tested).", check: "./sb signals; python3 scripts/session_signals.py"}
  - {concept: controls-follow-cost-level, status: met, how: "Each signal class carries a cost level (A for a signed statement rewritten, B for errors that change what an idea claims or where it sits, C for retrieval and wording); a new level A signal is an anomaly. The owner accepted this mapping on 2026-11-21.", check: "scripts/signals.py"}
---
Every batch close and fix runs the capture; anomalies (a new level A signal, or a class reaching a second independent batch) print in the batch result. review/signals/digest.md is the digest.

## Gaps
- close-the-production-loop: the owner's corrections in sessions write no record; agents acting against signed ideas in other projects need a check per project; uncertainty is not measured.
- no-silent-failure: the alert appears only when a session starts in this project.

## History
- 2026-11-21 r1: created (signals capture built)
- 2026-11-21 r2: signed-text check moved from log.jsonl to git history with sign-off timestamps
- 2026-11-21 r3: rate rule for established classes; SessionStart hook; owner accepted the class-to-level map
- 2026-11-22 r: controls-follow-cost-level check pointed at code that tests it (scripts/signals.py)
