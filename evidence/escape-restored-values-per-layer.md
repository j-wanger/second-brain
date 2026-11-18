---
name: Escape a value restored into a command for every language layer
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
When a real value is restored into a shell command, escape it for every language layer it passes through, such as shell inside SQL inside shell, so hostile data cannot run as code.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: README.md; values in unlisted languages get the value as is; its result is in per-layer-escaping-closed-injection-tests

## History
- 2026-11-18 b138: created from the veil repo study
