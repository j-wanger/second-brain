---
name: Reject suspicious patch shapes before submission
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before submission, code rejects a patch that is empty, touches more than 3 files, deletes over 50 lines and over 5 times its additions, only changes comments, repeats a line 4 or more times, or holds placeholder markers.

## Sources
- sources/repos/pepealonso95__TDAD.md: qwen_mini_interface.py; its measured effect is in patch-gate-cut-regressions-by-empty-patches

## History
- 2026-11-18 b148: created from the TDAD repo study
