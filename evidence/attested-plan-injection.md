---
name: Inject a plan as framed data and block it when its attestation fails
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Inject a plan file as untrusted data between delimiters carrying a nonce, byte count and SHA-256; in unattended modes, block injection when the plan is unattested or its hash does not match the attestation.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: inject-plan.sh; the code says the nonce alone cannot stop a forged end delimiter, since the plan writer can read it; unmeasured

## History
- 2026-11-17 b101: created from the planning-with-files repo study
