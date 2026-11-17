---
name: Fail closed only for guards that were declared
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
An absent policy manifest means a fresh machine; a present but unreadable one means failure, and the deny then covers only the events the missing policies declared.

## Sources
- notes/items/gh-failproofai-failproofai.md: src/hooks/pack-failclosed.ts

## History
- 2026-11-16 b45: created from the failproofai study
