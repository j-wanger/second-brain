---
name: "Web test agents gained most from being told what to test"
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Every model stayed below 30% end-to-end F1 at testing AI-built web apps (best 26.4), with coverage below 70%; given the gold checklist, two models reached 49.2 and 46.8, so choosing what to test was the bottleneck.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: Table 2, B.5; 100 generated apps, model matching judge

## History
- 2026-11-16 b55: created, from the WebTestBench paper note
