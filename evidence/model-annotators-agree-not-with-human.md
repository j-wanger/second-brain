---
name: Model annotators agreed with each other far more than with the human coder
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Model annotators from different families agreed with each other at kappa 0.76-0.89, while subject-area agreement with the human coder was only 43-50%; cross-model agreement did not show a match to human intent.

## Sources
- notes/items/arxiv-org-abs-2610-31715.md: Appendix A.2; one human coder, 60 statements, stopped early
- sources/repos/pzarzycki__github-coding-metastudy.md: companion site of the same census; Sonnet against Opus kappa 0.76-0.89, human against models 0.33-0.40 on statement kind

## History
- 2026-11-16 b61: created from the AGENTS.md census (arXiv 2610.31715)
- 2026-11-18 b150: Sources line from the agent-file census companion site; statement unchanged
- 2026-11-19 b168: attached to measure-labeller-agreement as evidence+ (promotion pass): annotators agreeing with each other did not show a match to the human coder, so agreement is read against people
- 2026-11-19 f-b168: verifier b168 (log 22451): detached from measure-labeller-agreement: it measures model annotators against one human coder, not agreement between people; kept on check-the-scoring-instrument
