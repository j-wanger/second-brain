---
name: Optimizing only the system prompt raised AIME accuracy
kind: finding
attached_to:
  - {to: improve-scaffold-before-weights, as: evidence+}
---
Optimizing only the system prompt on AIME 2022-2024 raised gpt-4.1-mini on AIME 2025 from 46.67% to 60.00%; one run on a small test set.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize_anything post; problem and trial counts not stated

## History
- 2026-11-17 b127: created from the GEPA repo study
