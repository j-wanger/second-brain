---
name: Ask the test generator for tests unlike the existing ones
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
When asking for more tests, instruct the generator to make the new tests look very different from the existing ones, so they cover cases the suite misses.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen prompt, one line; not ablated alone (unmeasured)
- sources/repos/Amocy-Wang__MUTGEN.md: replication package: the instruction is appended after each surviving mutant listed from the PITest report; no result numbers in the repo
- sources/repos/huangd1999__UnLeakedTestBench.md: each round appends a fixed user turn asking for a test different from earlier ones that covers different statements and branches, with earlier outputs kept in the conversation

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-17 b87: refined with the MUTGEN repo note; statement unchanged
- 2026-11-17 b131: Sources line from the UnLeakedTestBench repo study
