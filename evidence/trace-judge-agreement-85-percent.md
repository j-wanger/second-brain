---
name: A trace-annotating judge agreed only 84.9% within tolerance
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
An LLM judge annotating coding-agent traces reached only 84.9% agreement within tolerance, and lower across judge models.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: Sections 4-5 annotation of 2,801 traces; the note's unmeasured reading is that deterministic tool counts carry most of the signal

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark
- 2026-11-16 f-b59: statement no longer says deterministic tool counts carried most of the signal (verifier b59, log 9066): that is the note writer's unmeasured reading, now marked so on the Sources line
