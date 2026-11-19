---
name: Thirty annotations drove a large prompt-optimization gain
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With 30 expert annotations, reflective prompt optimization raised held-out accuracy on a subjective lead-scoring task by a mean 42.9 points across eleven models, all above 90% consistency over ten runs, at 15.4% higher cost per lead.

## Sources
- sources/repos/gepa-ai__gepa.md: a vendor guest post on one in-house task; eval-set size not given; the starting prompt was deliberately short

## History
- 2026-11-17 b127: created from the GEPA repo study
- 2026-11-17 f-b127: moved from improve-scaffold-before-weights to search-from-an-archive (verifier b127, log 17688): no weight-edit arm, so it says nothing about scaffold versus weight edits; GEPA's Pareto-front search is where its scaffold-search gain sits
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; a reflective-search gain with no archive comparison; it shows quality and cost moving with the prompt while each model is fixed); attached to record-harness-version as evidence+
