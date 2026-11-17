---
name: A phase-governed build's reports passed a suite that would not run
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In one comparison, the phase-governed agent's test suite would not import; after two fixes it passed 30 of 38 tests at 69.67% coverage, against 27 of 27 at 95.07% ungoverned, while its own report said "15/16 ACs verified".

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build Zenodo comparison report, omitted from the paper; one vignette; the import breaks may be version drift

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
