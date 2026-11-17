---
name: Masking early and summarizing late was slightly cheaper, if tuned
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
A hybrid that masks old tool output early and summarizes late was 7% cheaper than masking alone on 50 instances with one model; naive hybrid settings made cost worse.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: section 5.3

## History
- 2026-11-16 b50: created from The Complexity Trap
