---
name: Keep the egress proxy's request log as isolation evidence
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Log every allowed or blocked request as one JSON line (host, method, path without query, status, secrets injected). With an allowlist of only the model host, a log showing no other host shows the run fetched nothing else.

## Sources
- notes/items/gh-antfu-dev-container.md: the broker's request log; the isolation-evidence use is the note's proposal, unmeasured

## History
- 2026-11-16 b20: created from antfu/dev-container
