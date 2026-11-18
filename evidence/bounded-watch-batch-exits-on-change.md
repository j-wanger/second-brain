---
name: "A watch tool runs one bounded batch and exits on the first change"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A watcher the agent starts runs one bounded batch of observations (count 1-1000, interval 1-86400 s), exits at the first change and prints a literal marker line a harness can wake the agent on; nothing keeps watching afterwards.

## Sources
- sources/repos/prime-radiant-inc__shepherd-pr.md: pr-watch.py bounded_integer limits and the PRWATCH marker lines; the agent re-arms it after acting; unmeasured

## History
- 2026-11-18 b149: created from the shepherd-pr repo study
