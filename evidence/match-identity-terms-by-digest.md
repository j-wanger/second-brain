---
name: Match identity terms by digest, not a plaintext list
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
For identity or secret terms, keep only digests of the terms in the scanner's config and match tokens by digest; a plaintext blocklist would itself publish the terms.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: a public plaintext list suits policy words that are not secret; for identity words the note judges the list itself the leak (unmeasured)

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
