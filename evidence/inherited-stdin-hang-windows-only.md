---
name: A child with inherited piped stdin hung on Windows only
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
On Windows, a child process spawned with an inherited piped stdin hung at startup until a sibling reading that stdin exited; the same code worked on macOS. Reported on Node 12 to 23, 25.9, 26.5 and 27.

## Sources
- notes/items/gh-nodejs-node-issues-56537.md: one reporter's four-file reduction; the cross-process cause is inferred from libuv comments; open issue, no fix

## History
- 2026-11-16 b63: created from Node issue 56537
