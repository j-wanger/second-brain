---
name: A judge agent with read-only tools verifies each finding in the repository
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Run the judge of review findings as an agent session per pull request with read-only tools (read, grep, find, ls), told to verify claims in the code, not guess; an oversized diff is cut with a pointer to the files.

## Sources
- sources/repos/review-bench__ReviewBench.md: scripts/classifier/classify.ts and prompts.ts; the prompt still says to run commands though the code gives no shell (unmeasured)

## History
- 2026-11-18 b152: created from the ReviewBench repo study
