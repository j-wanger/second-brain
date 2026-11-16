---
name: A deliberate fault showed a mocked test passed wrong code
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Breaking the production code on purpose showed a weak test: a wrong audio-capability rule passed the old mocked test and failed the kept real-registry test.

## Sources
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: one pull request in a test-audit campaign

## History
- 2026-11-16 b38: created from the test-audit ledger
