---
name: "Confined model-written bugs were mostly valid and cheap; validation was not"
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Confined model-written bugs: 1.9M generated, about 434k confirmed, 85% syntactically valid against 59-62% for two learned mutators, at about $0.0004 per mutant; validating them took about 60,000 CPU core-hours.

## Sources
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm RQ1 and cost section; 15 Defects4J projects, GPT-3.5-turbo

## History
- 2026-11-17 b69: created from BugFarm
