---
name: Models still searched fragments of pseudonyms after being told not to
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence-}
---
Models searched for parts of pseudonymized identifiers (grep or SQL LIKE on fragments), which cannot map to real data; a static note that pseudonyms are opaque reduced this but did not eliminate it with a cheap model.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: docs/RESEARCH.md names fragment searches the main utility gap; observed, no counts

## History
- 2026-11-18 b138: created from the veil repo study; a utility cost of keeping values out, not a leak
