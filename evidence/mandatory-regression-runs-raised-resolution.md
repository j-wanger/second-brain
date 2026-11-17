---
name: A regression-test tool with mandatory before-and-after runs raised resolution
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Giving coding agents a tool running selected regression tests, mandatory before any edit and after the patch, moved one agent from 170 to 186 resolved and another from 325 to 351, with cost per instance down 23% and 8%.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune Table 3; one run each, Python only; the treatment bundles the tool, the mandatory runs and a ban on manual runs

## History
- 2026-11-16 b50: created from TestPrune
