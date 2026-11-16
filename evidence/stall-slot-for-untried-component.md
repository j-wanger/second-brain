---
name: On a stall, reserve one slot for a component never tried
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
If the score moved less than the noise band over w rounds, reserve one candidate slot for a component from a fixed vocabulary never tried; keep a declared component tag only if signals in the diff support it.

## Sources
- notes/items/gh-google-research-rrsi.md: stall_flag and rrsi/components.py; the note calls regex tagging fragile and domain-tuned

## History
- 2026-11-16 b21: created from RRSI
- 2026-11-16 f-b21: moved from search-from-an-archive to search-memory-as-tested-factors (verifier b21: RRSI keeps no archive; forcing an untried component from a fixed vocabulary is exploration over named factors)
