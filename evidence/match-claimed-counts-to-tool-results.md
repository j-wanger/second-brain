---
name: Match test counts the agent quotes against real tool results
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Detect fabricated tool output by parsing runner counts the agent quotes, such as 16 passed, and matching them against real tool results, including sums of the last k runs.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: verdicts.py check A

## History
- 2026-11-16 b44: created from agent-trace-integrity; quoted numbers are checked against what the tools printed
