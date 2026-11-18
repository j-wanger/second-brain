---
name: Blind checker returns PASS, FAIL or UNTESTED per criterion
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give the checker the artifact, criteria and paths, never the producer's verdict, and forbid edits. It returns one line per criterion, PASS, FAIL or UNTESTED with quoted evidence; a criterion it could not run is UNTESTED, never PASS.

## Sources
- notes/items/gh-mdalexandre-claude-code-lean-agents.md: lean-checker agent definition; overall verdict PASS, FAIL or BLOCKED
- sources/repos/mdalexandre__claude-code-lean-agents.md: repo study of agents/lean-checker.md; the checker quotes the deciding line or output per criterion
- sources/repos/sjarmak__codeprobe.md: a model reviewer returns one PASS/FAIL line per acceptance criterion citing an artifact path; subjective words forbidden, vague criteria failed (unmeasured)

## History
- 2026-11-17 b74: created from claude-code-lean-agents
- 2026-11-18 f-b155: verifier b155 (missed item): Sources line from the codeprobe repo study, its per-criterion PASS/FAIL reviewer rule; statement unchanged
