---
name: One summary line per failing test, full detail in a side file
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
For each failing test, write one line to a summary file (outcome, stage, last traceback line) and put the full test report in a side file the agent reads on request.

## Sources
- notes/items/gh-skylenage-ai-swe-ci.md: non-passed/summary.jsonl from generate_nonpassed_dir (unmeasured)

## History
- 2026-11-16 b53: created from the SWE-CI repo
