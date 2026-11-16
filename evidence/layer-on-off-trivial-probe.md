---
name: Weigh a harness layer by a trivial prompt with it on and off
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure the fixed token weight of a layer (a config pack, rules, skills) by running a trivial prompt several times with it on and off, on the same harness and model, reading provider-reported usage, not characters.

## Sources
- notes/items/testdino-com-blog-harness-overhead-benchmark.md: the note's proposal from the post's probe, three runs each way; costs cents

## History
- 2026-11-16 b40: created from TestDino's harness overhead benchmark
