---
name: A hand reproduction passed because the environment differed
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
In one scanner bug report, a hand reproduction came back clean because HOME differed: the environment changed what the scan checked.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: an issue commenter's reproduction

## History
- 2026-11-16 b45: created from the gitleaks issue 2129 study
