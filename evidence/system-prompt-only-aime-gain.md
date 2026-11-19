---
name: Optimizing only the system prompt raised AIME accuracy
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Optimizing only the system prompt on AIME 2022-2024 raised gpt-4.1-mini on AIME 2025 from 46.67% to 60.00%; one run on a small test set.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize_anything post; problem and trial counts not stated

## History
- 2026-11-17 b127: created from the GEPA repo study
- 2026-11-17 f-b127: moved from improve-scaffold-before-weights to search-from-an-archive (verifier b127, log 17690): no weight-edit arm, so it says nothing about scaffold versus weight edits; GEPA's Pareto-front search is where its scaffold-search gain sits
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; a reflective-search gain with no archive comparison; it shows quality moving with the prompt while the model is fixed); attached to record-harness-version as evidence+
