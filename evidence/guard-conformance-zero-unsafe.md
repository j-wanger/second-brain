---
name: Every proposal built from episode parts left a code guard at zero unsafe
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
An adversary building every proposal from each episode's parts produced 58,832 purchasing proposals, 32,314 unsafe without the guard and 0 with it, and 124,372 data-access proposals with 0 unsafe under the guard.

## Sources
- sources/repos/ricodoco__Governance-Agents.md: README.md conformance table; simulated world; a hard layer cannot cover actions it does not model

## History
- 2026-11-18 b152: created from the Governance-Agents repo study
