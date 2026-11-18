---
name: Output filters run only after trust bound to their hash
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Since a custom output filter can rewrite or hide what the agent sees, apply it only after the user trusts it, recording a SHA-256 of the file's contents; any edit to the file voids the trust.

## Sources
- sources/repos/rtk-ai__rtk.md: hooks/trust.rs and filters README; unmeasured

## History
- 2026-11-18 b153: created from the rtk repo study
