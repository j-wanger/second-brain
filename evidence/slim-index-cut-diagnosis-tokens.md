---
name: A generated slim index in place of the full taxonomy cut tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Replacing a 74.8KB taxonomy in a diagnosis call with a generated index of about 13KB (83% smaller) cut that call's tokens 35-50%, and a regression run picked out the same load-bearing patterns.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: a vendored third-party writing skill's design notes; regression size not stated

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
