---
name: Build ground-truth file sets from agreement across search backends
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Build each ground-truth file set from several search backends: keep files that at least 2 report, and send files only one reports to a model curator for a strict keep or reject vote.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/oracle_curator.md and src/codeprobe/mining/oracle_curator.py; tier-2 files are marked supplementary (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
