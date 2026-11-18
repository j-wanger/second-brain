---
name: "Give extensions a bounded model facade, not credentials"
kind: technique
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: technique}
---
Let local extensions call the sandbox's model only through a facade: methods that would return credentials or change providers throw, payloads are bounded, at most 4 calls run at once and a fifth fails fast, each with its own deadline.

## Sources
- sources/repos/pi-pod__pipod.md: extension-model-registry.ts, AUX_CLIENT_CONCURRENCY = 4, deadline default 60s, cap 5min; meant so a rogue extension cannot make the pod an open relay; unmeasured

## History
- 2026-11-18 b149: created from the pi pod repo study
