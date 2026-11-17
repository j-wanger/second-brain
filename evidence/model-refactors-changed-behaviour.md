---
name: Some model refactorings changed behaviour or added unrequested edits
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Among model refactoring solutions, 13 from GPT and 9 from Gemini were buggy: 18 changed behaviour and 4 did not compile. One did the requested inline, then added an unrequested rewrite that dropped a null check.

## Sources
- notes/items/arxiv-org-abs-2411-04444.md: Sec 4.2; 2024 models, Java, within-file refactorings

## History
- 2026-11-16 b64: created from Liu et al.'s LLM refactoring study
