---
name: A guard that parses shell kept finding new wrong inputs
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
A guard that parsed shell commands with a 1,689-line grammar met 14 to 24 new wrong inputs in each cross-model review round, and its strict mode credited under 1% of honest test runs.

## Sources
- notes/items/gh-primefoldtools-andon.md: CHANGELOG.md review rounds; one tool

## History
- 2026-11-16 b38: created from Andon
