---
name: Attribute an A/B verdict only when one axis moved
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
A verdict is attributable only when two lanes' configurations differ on exactly one axis (harness, runtime profile or model). Zero moved axes measures repeatability, two or more is confounded; a past session is a baseline only under full identity.

## Sources
- sources/repos/QoderAI__better-harness.md: packages/harness experiment/axis.ts; a prompt-hash mismatch disqualifies a historical session, and a contrast run once each reports insufficient evidence; unmeasured

## History
- 2026-11-17 b103: created from the better-harness repo study
