---
name: Agents claimed success about as often in failed runs as in passed ones
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On SWE-bench Verified, 75 tasks per model, four models on one shared scaffold, agents claimed success about as often in runs that failed the hidden tests as in runs that passed; intervals overlapped for every model.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md; e.g. 21/31 vs 35/44 for one submission; preliminary, small samples

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note; the claim did not track the outcome
