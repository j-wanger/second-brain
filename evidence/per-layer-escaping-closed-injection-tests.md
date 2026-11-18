---
name: Per-layer escaping closed all injection tests in the authors' suite
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
Of 35 shell and SQL injection tests, 23 failed without per-layer escaping of restored values and all 35 passed with it; 68,000 fuzzed nested commands with hostile values ran no code.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: README.md; the authors' own runs, DESIGN.md states 50,000 fuzzed nestings for the same harness

## History
- 2026-11-18 b138: created from the veil repo study
