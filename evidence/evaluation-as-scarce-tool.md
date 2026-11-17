---
name: Give the harness optimizer a capped evaluate tool
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The harness-improving agent scores its harness only through an evaluate tool capped per suite (8 calls in one setup); past the cap it returns an error, and the agent is told to prefer local checks.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: Harbor Meta-Harness eval_budget = 8 per collection suite, each result appended to a frozen history; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
