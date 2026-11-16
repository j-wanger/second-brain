---
name: Rerun under stricter isolation and diff the scores
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Measure how much of a score came from leakage: rerun a few runs with stricter isolation (no git history, no hidden files in the mount, network blocked) and diff the scores against the original runs.

## Sources
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: the note's inference from SWE-Bench Pro Verified's per-model score drops; proposed, unmeasured

## History
- 2026-11-16 b25: created from OpenAI's SWE-bench Pro audit note
