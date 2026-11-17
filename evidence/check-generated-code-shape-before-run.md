---
name: Check generated code's shape before running it
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse generated code before execution and require its expected shape, such as a final async function taking exactly one named argument; on failure, return the parse error as feedback and retry, up to 3 times.

## Sources
- sources/repos/MineDojo__Voyager.md: agents/action.py, Babel parse (unmeasured)

## History
- 2026-11-17 b99: created from the Voyager repo study
