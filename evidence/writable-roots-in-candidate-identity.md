---
name: Declare a harness candidate's writable roots and digest them into its identity
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Declare which files a harness candidate may change, reject settings that load packages, extensions or skills from outside it, and digest that policy into the candidate's identity, so the recorded version covers everything that runs.

## Sources
- notes/items/gh-rsi-gear-gear.md: Gear's pi mutation policy: AGENTS.md, .pi/settings.json, extensions, skills and prompts writable; the candidate runs offline in a Docker image; unmeasured

## History
- 2026-11-16 b23: created from Gear
