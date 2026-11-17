---
name: Retry a locked rename only while the destination is still absent
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On EACCES, EPERM or EBUSY, stat the destination and retry the rename only if it is still absent, else return the original error. Back off linearly to a 100 ms cap, yield between tries, and stop on elapsed time.

## Sources
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: graceful-fs polyfills.js lines 87-124, win32 only; 10 ms more per try, a 60-second window (about 600 tries), which the note warns makes a real permission error look like a stall

## History
- 2026-11-17 b82: created from the graceful-fs rename polyfill study
