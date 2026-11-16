---
name: Read failures before deciding what to measure
aliases: [error analysis, failure taxonomy, open coding of traces]
kind: process
parent: null
io: {input: about 100 real traces, operation: "note the first thing that went wrong in each; group notes into 5-10 named categories; count; fix plain bugs; build checks for what remains", output: a counted failure taxonomy and a short list of evaluators worth building}
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "found-versus-used is one split that reading failures can turn up"}
  - {to: deterministic-baseline-first, type: supports, why: "per category, a code check is preferred over a model judge"}
---
Before building evaluators, read real traces, note the first thing that went wrong in each, and group notes into a few named failure categories. Count them; fix plain bugs directly, and build checks only for categories that remain.

## Implementations
- notes/items/gh-hamelsmu-evals-skills.md: evals-skills error-analysis skill: random sample of about 100 full traces, observations not explanations, model grouping only after a human has read 30-50, stop when the last 20 traces add no category; one binary judge per remaining failure mode
- notes/items/jxnl-co-writing-2025-09-11-why-grep-beat-embeddings-in-our-swe-bench-agent-lesso.md: look at 5-10 examples end to end before any metric; a component metric (embedding quality) need not move the end score

## History
- 2026-11-16 b4: created from evals-skills; no idea in the store covers choosing what to measure
- 2026-11-16 b5: refined with the grep-vs-embeddings post; statement unchanged
