---
name: Merge only the head commit that review and tests passed, pinned in the merge call
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
A scheduled host command, not an agent, merges an agent's PR only if its exact head commit has success statuses for both independent review and tests, all CI passes, the base is current, and the merge call pins that commit.

## Sources
- sources/repos/OpenHands__extensions.md: github-delivery-watchdog worker.py; unmeasured

## History
- 2026-11-17 b101: created from the OpenHands extensions repo
