---
name: Inject a fixed-shape summary from a ledger, not a raw log tail
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
In unattended mode, replace a raw progress-log tail with a fixed-shape summary built from an append-only machine ledger and plan status counts, so no free text from disk and no timestamps reach the context.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: ledger-summary.sh; concurrent agents share one monotonic tick; unmeasured

## History
- 2026-11-17 b101: created from the planning-with-files repo study
