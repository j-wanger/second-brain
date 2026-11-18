---
name: Mask host toolchains so every host gives the agent the same tools
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
In the agent's sandbox, shadow listed toolchains and tools with /dev/null binds and empty read-only directories, resolved at each launch, so what the agent can run is the same on every host.

## Sources
- sources/repos/code-philia__Req2Test-Bench.md: req2test/inference/toolset.py; a toolchain installed later is masked too

## History
- 2026-11-17 b119: created from the Req2Test-Bench repo
