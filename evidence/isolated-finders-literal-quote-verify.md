---
name: Isolated finders, then verifiers that refute unquoted findings
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
  - {to: quote-bound-judgment, as: technique}
---
A review fans out six isolated finder agents (bug, security, performance, quality, regression, simplification), none told of the others; verifiers refute any finding whose quoted evidence is not literally in the source; one agent merges the rest.

## Sources
- sources/repos/eous__turnstone-memory.md: skills/review commands and agents

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
