---
name: Build delegation packets from full hashed sources and refuse oversize ones
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Assemble a delegation packet from the full bodies of the required instruction sections, each with its SHA-256; refuse a packet over 128 KiB rather than truncate it, and force re-review when the playbook's hash changed.

## Sources
- sources/repos/jisuzzzz__haechi.md: tools/delegate-task.mjs; the authors note a packet hash proves consistency, not receipt, compliance or quality

## History
- 2026-11-17 b134: created from the haechi repo study
