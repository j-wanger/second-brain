---
name: Policy labels follow process and data lineage
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Propagate policy labels along fork, exec, read, write and connect events, so a rule follows data and process lineage across subprocesses; declassify and endorse gates prevent everything becoming tainted, which would make every action a false positive.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: docs/rule-language.md; incremental O(1) update per event

## History
- 2026-11-17 b124: created from the ActPlane repo study
