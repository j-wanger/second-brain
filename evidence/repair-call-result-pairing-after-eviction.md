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
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22573): restored to keep-loaded-context-small (technique): repair after selective eviction serves pruning accumulated history, in that idea's scope; it does not carry out model-history-changed-only-where-content-enters
