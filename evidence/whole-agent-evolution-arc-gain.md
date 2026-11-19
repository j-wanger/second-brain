---
name: Evolving a whole agent's code raised ARC-AGI accuracy
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Evolving a whole agent's code from a 10-line seed into a 300+ line system raised Gemini 3 Flash on ARC-AGI v1 public test from 32.5% to 89.5% at about twice the cost per task; one run.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize_anything post and examples/arc_agi; no seeds stated; the agent is capped at 10 LLM calls per problem

## History
- 2026-11-17 b127: created from the GEPA repo study
- 2026-11-17 f-b127: moved from improve-scaffold-before-weights to search-from-an-archive (verifier b127, log 17689): no weight-edit arm, so it says nothing about scaffold versus weight edits; GEPA's Pareto-front search is where its scaffold-search gain sits
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; an evolutionary-search gain with no archive comparison; it shows quality and cost moving with the harness while the model is fixed); attached to record-harness-version as evidence+
