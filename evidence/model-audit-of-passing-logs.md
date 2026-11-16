---
name: "A model audits passing-run logs for shortcuts beside the rule check"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
A model reads the logs of runs that passed the rule-based check, looking for hardcoded exit codes and other shortcuts; a sample is kept only if it passes both.

## Sources
- notes/items/gh-gair-nlp-openswe.md: OpenSWE legitimacy check (paper 3.7); the note judges it covers for weak scripts that deterministic markers could close

## History
- 2026-11-16 b28: created, from OpenSWE's legitimacy check
