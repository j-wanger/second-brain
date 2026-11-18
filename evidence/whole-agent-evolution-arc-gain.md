---
name: Evolving a whole agent's code raised ARC-AGI accuracy
kind: finding
attached_to:
  - {to: improve-scaffold-before-weights, as: evidence+}
---
Evolving a whole agent's code from a 10-line seed into a 300+ line system raised Gemini 3 Flash on ARC-AGI v1 public test from 32.5% to 89.5% at about twice the cost per task; one run.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize_anything post and examples/arc_agi; no seeds stated; the agent is capped at 10 LLM calls per problem

## History
- 2026-11-17 b127: created from the GEPA repo study
