---
name: Most residual failures lay outside the verification probes
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
Bucketing 352 residual failures after an agent passed its verification hook showed 68% were reachable by expanding the hook's probe set, such as invalid flags and subcommand help.

## Sources
- sources/repos/OpenHands__benchmarks.md: AGENTS.md, internal retry run R22, not a published evaluation

## History
- 2026-11-17 b100: created from the OpenHands benchmarks repo study
