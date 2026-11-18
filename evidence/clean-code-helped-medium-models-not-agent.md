---
name: Clean code cut refactoring breaks for medium models but not for an agentic frontier tool
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
  - {to: passing-code-still-erodes, as: evidence+}
---
In a cited study, clean code (CodeHealth 9 or above) cut refactoring break rates by 15-30% for medium LLMs, while agentic Claude Code showed no significant difference.

## Sources
- notes/items/arxiv-org-abs-2604-07494.md: Borg et al. 2026 as cited by Triage; single-file refactoring; extension to multi-step tasks untested
- notes/items/arxiv-org-abs-2601-02200.md: the primary study; medium models' gap 8.6 to 15.1 points, relative risk 0.69 to 0.85, all significant; Sonnet 4.5 and Claude Code p = 0.44, 1,000 samples each
- sources/repos/codescene-research__ai-friendliness-forge-2026.md: the study's notebooks: healthy code broke less for all 7 models (gemma 44.26% vs 59.38%), significant for the five open models only; claude p_holm 0.439 on 1,000 files

## History
- 2026-11-16 b67: created from Triage
- 2026-11-17 b74: Sources line from the primary study (2601.02200); also attached to healthy-code-breaks-less
- 2026-11-17 b119: Sources line from the ai-friendliness-forge-2026 analysis repo; statement unchanged
