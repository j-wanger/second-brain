---
name: Log every harness rewrite with byte counts and hashes
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Whenever the harness changes a command, tool result, rendered context or inserted message, write one record with exact before and after byte counts and content hashes, none when nothing changed, so a verbatim control can be checked and savings attributed.

## Sources
- sources/repos/sydches__yuj.md: docs/token_savings.md and bash_quirks/_output.py (unmeasured)

## History
- 2026-11-18 b158: created from the Yuj repo study
