---
name: Oracles written from a requirement alone leaned slightly toward intent
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Given only a plain-language requirement and the signature, four of five models wrote oracles agreeing more with intended behaviour than with the implementation (DeepSeek-V3 0.889 vs 0.859), but the gap was about 0.02-0.03 with no intervals.

## Sources
- notes/items/arxiv-org-abs-2607-10277.md: 10 Defects4J Lang bugs, hand-written requirements and gold oracles; non-compiling oracles excluded

## History
- 2026-11-17 b79: created from the business-requirements oracle pilot
