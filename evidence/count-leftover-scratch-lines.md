---
name: Count lines left in scratch folders as a cost signal
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Count the lines an agent leaves in scratch or temp folders of its output, using a fixed folder list, as a deterministic cost signal beside the pass rate.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: proposed by the note after one run left 41,265 scratch lines; not to be selected on until a run shows leftover junk

## History
- 2026-11-16 b14: created from the SlopCodeBench post
