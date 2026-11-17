---
name: Keep blocked and allowed example lines for each tricky pattern
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Keep a unit test holding blocked and allowed example lines for each tricky pattern in a term list, so the matcher must both reject the bad and accept the lookalike.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: blocked_terms_unittest.py

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
