---
name: "Ask a person once per new host, then remember the answer"
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Build the egress allowlist interactively: the first request to each hostname blocks while a person chooses allow host, allow wildcard or deny, and the answer holds for the sandbox's lifetime.

## Sources
- sources/repos/earendil-works__gondolin.md: host/examples/confirm-bash.ts, an example rather than the default policy

## History
- 2026-11-17 b122: created from the Gondolin repo note
