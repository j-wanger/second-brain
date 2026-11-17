---
name: A memory write must quote the user's own turn
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Each proposed memory change must cite exact quotes (at most 8, each at most 500 characters) from the current user turn; a quote not found there rejects the change, so pasted, retrieved or tool text cannot create a rule.

## Sources
- sources/repos/YujunZhou__tellonce.md: lib/memory_judge.py; quotes are matched against the redacted turn; unmeasured

## History
- 2026-11-17 b109: created from the tellonce repo study
