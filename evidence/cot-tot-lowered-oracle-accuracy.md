---
name: For gpt-4o-mini on 36 real bugs with bug-exposing test prefixes, chain-of-thought and tree-of-thought oracles were less accurate than zero-shot
kind: finding
attached_to:
  - {to: better-contract-over-more-reasoning, as: evidence+}
---
Generating test oracles for 36 real bugs from given bug-exposing prefixes, zero-shot prompting was most accurate (54.56%), then few-shot (51.30%); chain-of-thought and tree-of-thought were lowest (31.11%, 29.26%).

## Sources
- sources/web/arxiv-2601-05542.md: one small model, buggy scenarios only; the authors suggest broader reasoning yields oracles for general scenarios rather than the given prefix; CoT and ToT compilation rates were also low, which may drive part of the accuracy gap; no contract or verification arm was tested

## History
- 2026-11-24 b184: created; evidence+ on better-contract-over-more-reasoning: asking for more reasoning lowered oracle accuracy in this setting
