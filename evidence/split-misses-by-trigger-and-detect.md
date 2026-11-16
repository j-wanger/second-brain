---
name: "Score each test on each fault twice: triggered and detected"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Per test and fault, record trigger (its inputs make the faulty output differ from the reference) and detect (an assertion fails). Triggered but undetected is an oracle failure; never triggered is an input failure.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: Sec. IV-A; output difference against the reference, not branch coverage as in split-survivors-by-reach

## History
- 2026-11-16 b27: created from the traditional test criteria study
