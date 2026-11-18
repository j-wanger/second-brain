---
name: On SWE-bench Verified, the task statement alone carried most judged difficulty signal
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Judge features from the problem statement alone raised success-prediction AUC on SWE-bench Verified from 0.7175 to 0.7869; adding tests and the gold solution reached 0.8481, and dropping the test patch cost only 1-3 points.

## Sources
- sources/repos/dariakryvosheieva__agent-psychometrics.md: experiment_new_tasks README; one judge model, four benchmarks, auditor features fixed rather than re-extracted per level; on GSO the statement moved AUC only 0.7137 to 0.7277 of the full 0.7952, so the solution carried most signal there

## History
- 2026-11-17 b121: created from the agent-psychometrics repo study
- 2026-11-17 f-b121: verifier b121 (log 16905): name scoped to SWE-bench Verified; on GSO the problem statement carried little of the signal (limit added to the Sources line)
