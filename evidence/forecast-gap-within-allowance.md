---
name: Pick the cheap solver only when forecast success is within an allowance
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
A judge forecasts whole-task success for a cheap and a capable solver given their profiles and the harness; choose the cheap one only when the forecast gap is within a set quality allowance. Forecasts are raw, not calibrated.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router/llm_v2.py; experimental, for evaluation; a hidden final grader does not count as available feedback

## History
- 2026-11-17 b89: created from the litellm repo note
