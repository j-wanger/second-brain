---
name: Retry a delete only for transient codes on the exact path
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry a failed delete only for transient codes (EBUSY, EMFILE, ENFILE) and only when the error names the exact path being removed, with a short bounded backoff of about 200 ms in all.

## Sources
- notes/items/gh-isaacs-rimraf.md: src/retry-busy.ts; waits 1.2 times longer each try until the total passes 200 ms, then up to 10 more tries with no wait

## History
- 2026-11-16 b37: created from rimraf
