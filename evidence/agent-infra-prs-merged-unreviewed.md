---
name: On open-source datasets, agent PRs drew human review less often, and many that changed both application code and deployment infrastructure merged silently
kind: finding
attached_to:
  - {to: controls-follow-cost-level, as: evidence+}
---
On AIDev v5 and MOSAIC-3M, agent identity reduced the odds of human review by 63.7% against human peers; 43.1% to 56.2% of PRs changing both application code and CI or deployment manifests merged silently, in a median under 31 minutes.

## Sources
- sources/web/arxiv-2610-12849.md: observational preprint; the causal reading rests on conditional exchangeability; such dual-scope PRs were 4.48% to 4.55% of agentic PRs

## History
- 2026-11-24 b185: created from the causal study of agent PRs that co-modify code and deployment infrastructure
- 2026-11-24 f-b185: verifier b185 (log 23467): name narrowed to the dual-scope PRs (application code plus deployment infrastructure) the silent-merge rate is about
