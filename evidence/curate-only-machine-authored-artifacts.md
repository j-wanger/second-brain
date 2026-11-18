---
name: Automatic curation may rewrite only machine-authored artifacts
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Let automatic curation rewrite only artifacts whose provenance record marks them machine-authored; hand-written ones have no record and are off-limits, and writing the record fails when author and reviewer share a model family or either is unknown.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/provenance.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; origin records decide what automation may rewrite
