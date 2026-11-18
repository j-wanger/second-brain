---
name: A rule in a short doc behind one clear link was followed in every run
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
In a rule-placement benchmark, a rule kept in a short doc behind one clear link from the loaded CLAUDE.md was followed in every run, at equal cost; rules buried among other text broke.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: README summary of the jhipster-clock-authorities study; tasks designed so copying nearby code breaks a rule

## History
- 2026-11-17 f-b119: created from the agent-rules-bench line on small-always-loaded-layer (verifier b119, log 16645): an observed study result is a finding, not an Implementations line
