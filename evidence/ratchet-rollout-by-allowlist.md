---
name: Roll out a check as a ratchet from an allow-everything list
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Start a new check with an allowlist that permits everything; each project copies it and deletes entries as it cleans up, and the global allowlist is emptied last, so the check blocks project by project.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: the global unblocked file began as a symlink to the blocked list and was emptied in one commit

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
