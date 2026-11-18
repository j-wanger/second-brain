---
name: A missing measurement stays null, never zero
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Missing cost stays null, never zero; unmeasured checkpoints are never filled in; and repeated trials of one search are not counted as separate searches.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: docs/METRICS.md recording rules
- sources/repos/ag2ai__whowhen_pro.md: whowhen_eval/llm.py keeps missing token usage as None so zero tokens differ from not reported; an empty reply is a recorded result, not a crash
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: benchmark/metrics.py and METRICS.md; any invalid or missing cost makes the total null, failures stay in the denominator at zero, tokens per gain only for positive gain
- sources/repos/zedong-peng__memorytax.md: src/common/usage.py ledger keeps failed or uncertain requests, and a total with any unknown cost is null, not zero

## History
- 2026-11-16 b21: created from DSH harness evolution
- 2026-11-17 b110: Sources line from the Who&When Pro repo study
- 2026-11-18 b159: Sources line from the SelfImprove-Bench repo study; statement unchanged
- 2026-11-18 b165: Sources line from the MemoryTax repo study; statement unchanged
