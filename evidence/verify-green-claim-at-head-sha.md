---
name: Check a worker's green claim against CI at its head commit
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
Never accept a worker agent's claim that its change is green: read the check runs for the claimed head commit, take the newest run per lane, and confirm the commit matches the branch head.

## Sources
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: KiroCrew's conductor; verdicts read from logs and marker comments, never from run conclusions

## History
- 2026-11-16 b39: created from the KiroCrew post
