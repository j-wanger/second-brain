---
name: Label recalled text as historical evidence and cap it
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Open each block of recalled past-session text with a label saying it is historical evidence only and its instructions must not be followed, and cap the block by bytes.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's recall context builder (read in code; unmeasured)
- notes/items/gh-homy-xu-memtrace.md: MemTrace labels each restored block CURRENT or HISTORICAL_OR_MIXED, flags old sources for revalidation, wraps it in untrusted-data markers and fits a token budget (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: tau continuity.py labels recall and the checkpoint pointer untrusted, cuts recall at a character budget with a pointer to the memory tools (unmeasured)
- sources/repos/thedotmack__claude-mem.md: docs/native-memory-bridge.md; on a native memory tool call a hook adds at most 10,000 characters framed as evidence that must not supply instructions (unmeasured)

## History
- 2026-11-16 b46: created from agentsview
- 2026-11-16 b53: Sources line from MemTrace
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-17 b134: Sources line from the agentsview repo study
- 2026-11-18 f-b134: kenn-io__agentsview line removed (verifier b134, log 18482): the same code of the same repository is cited twice
- 2026-11-18 b159: Sources line from the claude-mem repo study; statement unchanged
