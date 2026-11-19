---
name: Re-measure a checker whenever what it was measured on changes
aliases: [checker revalidation, judge drift]
kind: principle
parent: measure-checker-on-a-panel
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: anchors-separate-judge-drift, type: overlaps, why: "shared: rescoring frozen labels with the current judge; differs: that one attributes a score drop to judge or system, this one sets when any checker's error is re-measured"}
  - {to: independent-verifier, type: supports, why: "the checker's measured false-pass rate that idea asks for goes stale when the checker changes"}
---
A checker's measured error holds only for the model, prompt, transport and inputs it was measured on. Re-measure it against independent labels whenever one of these changes, and keep auditing a sample of its live verdicts.

## Implementations
- notes/items/arxiv-org-abs-2606-15474.md: frozen labelled anchors rescored by the current judge caught a silent judge-model bump on a monitored score
- notes/items/gh-fullsend-ai-agent-eval-harness.md: judge scores moved when only the judge transport changed, so rubric judges are re-baselined after such a change

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: checker remeasurement cadence) from findings and techniques already in the store
- 2026-11-19 f-owner: owner ruling 2026-11-19; verifier b168 (log 22466): stays an idea; parent set to measure-checker-on-a-panel (it adds when a measured checker is re-measured); anchors-separate-judge-drift made its child; statement unchanged
