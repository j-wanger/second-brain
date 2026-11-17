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

## History
- 2026-11-16 b46: created from agentsview
- 2026-11-16 b53: Sources line from MemTrace
