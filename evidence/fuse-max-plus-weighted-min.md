---
name: Fuse lexical and vector scores as max plus a share of min
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Fuse a lexical and a vector score as the larger plus 0.3 times the smaller, so the dominant signal is kept and agreement between the two is rewarded.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: search_reader.py, FUSION_FORMULA_VERSION max+0.3*min/v1 (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
