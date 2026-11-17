---
name: A find-what-you-missed review round bought recall with noise
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Reflection rounds told the review likely missed bugs raised GPT-5.2 recall from 27.0% to 32.8% but cut usefulness from 83.6% to 66.1% and SNR from 5.11 to 1.95; GPT-5-mini recall rose 18.4% to 27.6%, SNR fell 2.89 to 0.91.

## Sources
- notes/items/arxiv-org-abs-2603-11078.md: CR-Bench Table 4, 174 verified items, one run per cell, model judge with no agreement check; the prompt said to keep doubtful findings

## History
- 2026-11-17 b74: created from CR-Bench
