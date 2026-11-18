---
name: A static note tells the model pseudonyms are opaque
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Add a fixed system note saying personal data was replaced by consistent pseudonyms that must be used whole; keep it static so the prompt cache still hits, and add it only on agent requests that carry tools.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: prototype/veil/anthropic.py, PSEUDONYM_NOTICE; its effect is in pseudonym-fragment-searches-persist

## History
- 2026-11-18 b138: created from the veil repo study
