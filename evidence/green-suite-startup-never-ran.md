---
name: A refactor broke startup under about 2,700 green tests
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
A refactor rename made startup throw on every run, so shutdown flush and daily cleanup never ran, while about 2,700 tests stayed green.

## Sources
- notes/items/gh-xpropel-pi-remote.md: from the project's refactor log and changelog

## History
- 2026-11-17 b85: created from Pi-Remote
