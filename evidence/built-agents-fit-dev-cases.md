---
name: Agents built against visible cases failed held-out ones
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Agents built from a requirement with visible-case feedback averaged 11.2 of 100 held-out (median 3.4). Eleven builds ending at 90 or above on dev averaged 9.9 held-out; one hard-coded its two dev cases.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE Creation stage, 50 runs; 20 scored zero
- sources/repos/VectorSpaceLab__AgentSWE.md: the repo README restates the Creation result, 50 runs averaging 11.2 of 100 with 20 at zero; five builders in one harness

## History
- 2026-11-16 b52: created from AgentSWE
- 2026-11-17 b108: Sources line from the AgentSWE repo
