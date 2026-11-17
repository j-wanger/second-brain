---
name: Swap private values for stable pseudonyms before the model sees them
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A local proxy replaces real personal data and secrets with keyed-hash pseudonyms in the original's shape before a request leaves; being deterministic, they keep prompt-cache prefixes byte-stable. Real values return only in local tool calls; network tools get none.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's token and shell-rehydration modules (read in code); its audit lines name path, kind and token, never the value

## History
- 2026-11-16 b46: created from veil
