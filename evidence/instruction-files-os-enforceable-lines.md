---
name: Instruction files hold many OS-enforceable rules
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In 228 CLAUDE.md and AGENTS.md files from 144 repositories, keyword extraction found 3,762 candidate rule lines; 529 were enforceable at the OS (version-control gates, secrets, test before commit, workspace bounds), in 101 repositories.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: docs/empirical-study/README.md; keyword and category extraction, not hand-labelled; raw corpus not kept in the repo

## History
- 2026-11-17 b124: created from the ActPlane repo study
