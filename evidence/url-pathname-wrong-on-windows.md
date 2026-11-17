---
name: A file URL's pathname is not a Windows path
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
On Windows, new URL(...).pathname of a file URL yields /C:/... with percent-escapes, and resolving it against another drive gives D:\C:\x; fileURLToPath gives the correct path.

## Sources
- notes/items/gh-eslint-rewrite-pull-59.md: checked with path.win32 emulation on macOS, not on a Windows host

## History
- 2026-11-17 b77: created from ESLint rewrite PR 59
