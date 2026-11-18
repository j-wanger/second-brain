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
- sources/repos/kenn-io__agentsview.md: repo study, internal/recall/context.go and rank.go: entries are packed under a byte budget with per-entry caps, and injection bait is flagged per entry and stripped from lexical queries (unmeasured)

## History
- 2026-11-16 b46: created from agentsview
- 2026-11-16 b53: Sources line from MemTrace
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-17 b134: Sources line from the agentsview repo study
