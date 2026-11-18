---
name: Requiring read files cut unread citations to zero
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Without the rule that final files must have been read, 146 of 287 agent answers cited files never read; with it, none did, file F1 rose slightly from 0.3007 to 0.3113, and read steps fell from 979 to 918.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: v1_4_trajectory_results.md; one model, one run per variant; prompts differ between the two runs beyond the rule

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
