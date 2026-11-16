---
name: A coverage-guided test diet cut 23% of cases but lost real checks
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
A coverage-guided diet removed 3,414 cases and 278 files, cutting suites from 14,587 to 11,173 cases (23.4%) within a 3-point per-metric coverage budget; a security review then restored three cut checks.

## Sources
- notes/items/gh-open-inspect-background-agents.md: PR #2230; the authors note coverage overlap is not assertion equivalence

## History
- 2026-11-16 b37: created from Open-Inspect background agents
