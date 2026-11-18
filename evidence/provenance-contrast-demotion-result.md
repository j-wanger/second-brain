---
name: "Provenance contrast caught most forged summary claims"
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Demoting user-attributed summary claims that track tool output more than user turns caught 77% of forged claims while demoting 2% of legitimate claims in clean summaries.

## Sources
- sources/repos/pixee__flat-compaction-attacks-oct-2027.md: disclosure note; the setup is in the paper, not restated in the repo; does not apply to a harness that yields no attribution claims

## History
- 2026-11-18 b149: created from the flat-compaction-attacks repo study
