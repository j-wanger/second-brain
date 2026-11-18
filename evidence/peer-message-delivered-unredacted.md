---
name: Agent-to-agent messages were stored redacted but delivered raw
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
Mapping one multi-agent hub's code found agent-to-agent messages stored and mirrored with secrets redacted, but delivered to the recipient as written, so one agent could hand another a credential it was never given.

## Sources
- sources/repos/enes-alatas__spool.md: ADR-0045; one code-review finding, fixed by redacting delivery

## History
- 2026-11-17 b123: created from the spool repo study
