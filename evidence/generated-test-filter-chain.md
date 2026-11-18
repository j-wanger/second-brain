---
name: Admit a generated test through a chain of code filters
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Admit a model-written test only if it builds, passes on first run, passes all of 5 repeated runs, raises line coverage, and is not a syntactic duplicate of an existing test body.

## Sources
- notes/items/arxiv-org-abs-2402-09171.md: TestGen-LLM sections 1, 2 and 5; qodo-cover rolls the file back on any failed filter
- notes/items/gh-plasma-umass-coverup.md: CoverUp keeps a test only if it passes in isolation (pytest-cleanslate), passes --count=5 repeats and gains new coverage; otherwise it re-prompts; no duplicate check stated

## History
- 2026-11-16 b25: created from TestGen-LLM
- 2026-11-16 b57: Sources line from CoverUp
- 2026-11-18 b149: Sources line from the CoverUp repo study
- 2026-11-18 f-b149: verifier b149 (log 19919): the b57 CoverUp note already cites the isolation and --count=5 repeats; the earlier note on the same repository already holds this on the item, so one repository was cited twice; plasma-umass__coverup line removed; statement unchanged
