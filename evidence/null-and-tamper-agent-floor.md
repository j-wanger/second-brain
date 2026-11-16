---
name: Run null, random and tampering agents through the grader
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run null, random and state-tampering agents through the grader; any score above the floor is a grader bug. Isolate the agent from the evaluator, keep gold data out of reach, and count crashed tasks as zero.

## Sources
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: RDI's trustworthy-benchmark checklist, cited by the review

## History
- 2026-11-16 b20: created from Epoch AI's SWE-bench Verified review
