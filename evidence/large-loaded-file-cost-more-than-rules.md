---
name: A large always-loaded instruction file cost more than lint rules
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A large always-loaded CLAUDE.md, 15.7k extra tokens per session, cost 20% more per run than the same conventions as lint rules (+1% to +42%, p = 0.016). Breaks were 3/16 against 0/16, not significant.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: confirmatory study on one project with one large file, 16 runs per arm; all 3 breaks were Haiku; shared prompt cache makes the measured tax differ from the derived one

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
