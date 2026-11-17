---
name: Match test counts the agent quotes against real tool results
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Detect fabricated tool output by parsing runner counts the agent quotes, such as 16 passed, and matching them against real tool results, including sums of the last k runs.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: verdicts.py check A
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: verdicts.py check A; truncated or unlogged test output gives insufficient evidence instead of a flag

## History
- 2026-11-16 b44: created from agent-trace-integrity; quoted numbers are checked against what the tools printed
- 2026-11-17 b89: Sources line from the repo note
