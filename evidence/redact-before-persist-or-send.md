---
name: Redact secrets from user turns before storing or sending them
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Regex-redact secrets such as private keys, API keys and tokens from each user turn before it is written to any log or sent to the model that writes memory.

## Sources
- sources/repos/YujunZhou__tellonce.md: lib/redaction.py, shared patterns across the compliance and alert logs; unmeasured

## History
- 2026-11-17 b109: created from the tellonce repo study
