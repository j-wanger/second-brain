---
name: A redacting proxy reported zero leaks over 71 live requests
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
A redacting proxy's author reported 0 seeded values reaching the provider over 71 live requests, and 21 of 21 bypasses contained, checked by a canary harness that fails if any seeded value goes upstream.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: headline numbers from the author's own runs, unverified; zero in 71 still allows a rate of a few percent

## History
- 2026-11-16 b46: created from veil
