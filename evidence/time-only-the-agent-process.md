---
name: Time the agent process apart from setup, grading and harness overhead
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Report agent wall time as only the time the agent process ran, leaving out environment startup, verifier and judge time and harness overhead, beside cost per task from list token prices.

## Sources
- notes/items/artificialanalysis-ai-agents-coding-agents.md: Artificial Analysis methodology page; published only as a mean, so a tail of timeouts can dominate it

## History
- 2026-11-17 b83: created from the Artificial Analysis Coding Agent Index
