---
name: An exemption works only when spelled exactly like the rule it removes
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Remove a blocked pattern only by an allowlist entry spelled exactly like it, so a typo in the exemption keeps blocking instead of opening a gap.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: an exact-spelling entry removes that regex as a set difference

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
