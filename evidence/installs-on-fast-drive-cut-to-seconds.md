---
name: Moving installs to the fast runner drive cut them to seconds
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
On hosted Windows CI, moving Python installs onto the fastest writable drive cut nine installs from 43 s to 2.2 s median over six paired runs.

## Sources
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: uv PR #21630; one project's CI

## History
- 2026-11-17 b77: created from uv's setup-dev-drive script
