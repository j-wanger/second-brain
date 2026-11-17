---
name: After selective eviction, repair tool-call pairs in a fixed order
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
After evicting context entries, strip tool calls whose results were evicted, drop assistant turns left empty, then drop tool results orphaned against what remains; otherwise a malformed transcript is silently run and recorded as valid.

## Sources
- sources/repos/VUAISec__ARCBench.md: compaction module comment; order matters because stripping calls can empty an assistant turn; unmeasured

## History
- 2026-11-17 b107: created from the ARCBench repo study
