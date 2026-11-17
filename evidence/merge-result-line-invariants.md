---
name: Check every clean merge with line rules and turn a failure into a conflict
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Check each clean automatic merge with language-free rules: lines both sides kept survive, no line appears more than o + t - n times, no name gains extra bindings, and it still parses. Any failure becomes a conflict.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: crates/weave-core/src/verify.rs; read, not run

## History
- 2026-11-17 b82: created from the weave repo study
