---
name: Merge validated bugs into multi-fault tasks
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Merge two or more already-validated bug patches in one file or module to make multi-fault tasks at no extra cost.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith combine; 96.9% yield; a median of 15 tests broken against 4-7 for single bugs, so easier to catch (the note's inference)
- notes/items/gh-swe-bench-swe-smith.md: repo bug_gen/combine/same_file.py and same_module.py
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench builds two- to four-bug variants by a deterministic three-way merge of single-bug variants, dropping pairs whose added lines conflict

## History
- 2026-11-16 b25: created from SWE-smith
- 2026-11-16 b28: Sources line added, from the SWE-smith repo
- 2026-11-16 b70: Sources line added, from DebugBench
