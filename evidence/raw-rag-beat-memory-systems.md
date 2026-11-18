---
name: Retrieval over raw history beat almost every memory system
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Two-round retrieval over raw history beat almost every one of 11 memory systems on almost every cell at matched retrieval scope (LongMemEval: 90.0 against 84.0 and 63.0); memory won a few cells by 0.1 to 3.9 points.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Table 1; conversational QA, 10-20% subsets, an LLM judge, no significance tests; the baseline harness is not yet released

## History
- 2026-11-16 b40: created from Memory Tax
- 2026-11-17 b131: Sources line from the Memory Tax repo study
- 2026-11-18 f-b131: hexuan21__MemoryTax line removed (verifier b131, log 18104): the repo project page's 90-of-99 tally is the paper's own Table 1 result, so one result is now cited twice
