---
name: Swap private values for stable pseudonyms before the model sees them
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A local proxy replaces real personal data and secrets with keyed-hash pseudonyms in the original's shape before a request leaves; being deterministic, they keep prompt-cache prefixes byte-stable. Real values return only in local tool calls; network tools get none.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's token and shell-rehydration modules (read in code)
- sources/repos/lemonadesaltbagel__veil.md: repo study, prototype/veil/anthropic.py sink policy: full for shell and read tools, none for unknown tools and for shell commands matching a network-egress regex (curl, ssh, git push)

## History
- 2026-11-16 b46: created from veil
- 2026-11-16 f-b46: audit-line clause removed from the Sources line (verifier b46, log 6670): not part of this technique; now an Implementations line on keep-private-values-out-of-context
- 2026-11-18 b138: Sources line from the veil repo study; statement unchanged
