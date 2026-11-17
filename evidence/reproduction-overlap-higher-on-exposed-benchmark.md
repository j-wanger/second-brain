---
name: Reproduced functions overlapped the gold patch more on an exposed benchmark
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
With patched functions blanked out, one model's rewritten bodies reached 34.9% 5-gram overlap with the gold patch on SWE-bench Verified against 13.9% on outside repositories.

## Sources
- notes/items/arxiv-org-abs-2506-12286.md: one OpenAI reasoning model, single runs

## History
- 2026-11-16 b67: created from The SWE-Bench Illusion
