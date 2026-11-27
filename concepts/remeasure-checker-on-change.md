---
name: Re-measure a checker when it changes; reassess it when its use changes
aliases: [checker revalidation, judge drift]
kind: principle
parent: measure-checker-on-a-panel
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: independent-verifier, type: supports, why: "the checker's measured false-pass rate that idea asks for goes stale when the checker changes"}
---
Re-measure reliability when a checker changes; reassess changes in use or conditions that affect validity. Inspect recurring outcomes as consequences and drift warrant, keep claims within the evidence's scope, and reuse what still applies.

## Implementations
- notes/items/arxiv-org-abs-2606-15474.md: frozen labelled anchors rescored by the current judge caught a silent judge-model bump on a monitored score
- notes/items/gh-fullsend-ai-agent-eval-harness.md: judge scores moved when only the judge transport changed, so rubric judges are re-baselined after such a change

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: checker remeasurement cadence) from findings and techniques already in the store
- 2026-11-19 f-owner: owner ruling 2026-11-19; verifier b168 (log 22466): stays an idea; parent set to measure-checker-on-a-panel (it adds when a measured checker is re-measured); anchors-separate-judge-drift made its child; statement unchanged
- 2026-11-22 b176: anchors-separate-judge-drift demoted to technique anchors-separate-judge-drift, attached here (second-source pass: every anchor item comes from one paper; rescoring frozen labelled anchors with the current judge is a way of re-measuring the checker against independent labels, which the parent's claim covers; both verifiers accepted)
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/9 (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md); reviewer-accepted wording (review/verification-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
