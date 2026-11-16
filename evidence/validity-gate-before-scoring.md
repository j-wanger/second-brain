---
name: Drop malformed variants with code before paid evaluation
aliases: [compile check, validity gate]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before scoring a variant, a code check drops it if its output lacks the expected score fields, holds only empty patches, or covers the wrong number of tasks. Broken variants never reach the expensive evaluation.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine is_compiled_self_improve filters children before the benchmark run
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness validates the import and smoke-tests each candidate before the full benchmark run

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from Meta-Harness; statement unchanged
