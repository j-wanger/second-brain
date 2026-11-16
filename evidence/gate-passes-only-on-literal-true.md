---
name: A gate prints one verdict line and only a literal true skips work
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
The gate prints exactly one line, verified=true or false, and always exits 0. Later jobs run unless the line is literally true, so a broken gate never becomes a skip; reasons are escaped so they cannot inject a second line.

## Sources
- notes/items/gh-capeofgoodcode-prepush-ci.md: docs/ci/gate.sh and core/verify.py; read, not run

## History
- 2026-11-16 b36: created from prepush-ci
