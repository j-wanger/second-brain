---
name: Trust profile set by source class at ingestion
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
The ingestion boundary gives each context item a trust profile by its source class, never by its content; a source not authoritative for a target such as policy or approval is rejected when it tries to set it.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: docs/agile-v-runtime/16_CONTEXT_TRUST_CONTRACT.md and contracts/semantics.py; eleven source classes, an authority-bearing target from a non-authoritative source returns CONTEXT_AUTHORITY_ESCALATION

## History
- 2026-11-17 b87: created from the Agile V skills repo note
