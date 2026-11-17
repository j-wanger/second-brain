---
name: Test-weakening signals were mostly false alarms on merged PRs
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On 198 merged PRs (84 by agents), maintainer review found 0 truly weakened; precision was 43.5% for test-removed and 20% for assertions-removed, so most flagged changes were justified.

## Sources
- notes/items/gh-mykytastel-repopilot.md: the project's own integrity report; one labeler, the same model that wrote the detectors; production precision listed as open

## History
- 2026-11-16 b46: created from RepoPilot
