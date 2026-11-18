---
name: A skill fired on a fifth of out-of-scope prompts despite exclusions
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
On 25 prompts run 3 times each, a skill fired on 88% of in-scope and 21% of out-of-scope prompts after its description named exclusions, against 81% and 20% before; a named exclusion still fired 3 of 3.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: docs/user-guide.md; one skill; the authors say the 95% ranges overlap, so the change is within the noise

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
