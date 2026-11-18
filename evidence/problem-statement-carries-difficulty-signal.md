---
name: The task statement alone carries most judged difficulty signal
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Judge features from the problem statement alone raised success-prediction AUC on SWE-bench Verified from 0.7175 to 0.7869; adding tests and the gold solution reached 0.8481, and dropping the test patch cost only 1-3 points.

## Sources
- sources/repos/dariakryvosheieva__agent-psychometrics.md: experiment_new_tasks README; one judge model, four benchmarks, auditor features fixed rather than re-extracted per level

## History
- 2026-11-17 b121: created from the agent-psychometrics repo study
