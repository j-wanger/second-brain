---
name: A five-agent detection pipeline was unstable; one call plus code metrics matched it
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A 5-agent detection pipeline swung between 0 and 18 detected spans and spent 54% of wall-clock on detection by loading a 587-line taxonomy twice; one diagnosis call plus deterministic metrics gave comparable quality.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: a vendored third-party writing skill's design notes; run counts not stated, comparable quality not quantified

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
