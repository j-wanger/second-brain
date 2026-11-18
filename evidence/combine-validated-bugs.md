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
- sources/repos/SWE-bench__SWE-smith.md: create_instances.md: patches in one file or module are combined only if all apply cleanly
- sources/repos/thunlp__DebugBench.md: repo study: three-way merges of single-bug diffs against the oracle make 2-, 3- and 4-bug instances, conflicts dropped, up to 250 sampled per file

## History
- 2026-11-16 b25: created from SWE-smith
- 2026-11-16 b28: Sources line added, from the SWE-smith repo
- 2026-11-16 b70: Sources line added, from DebugBench
- 2026-11-17 b104: Sources line from the SWE-smith repo study
- 2026-11-18 b159: Sources line from the DebugBench repo study; statement unchanged
