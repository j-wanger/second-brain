---
name: A 3k-line harness matched a 75k-line one, and its prompts alone did too
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
On 240 held-out questions with one model, a grown 3k-line harness scored 83.8% against 80.8% for a 75k-line base and 85.0% for a large SDK; the base given the small harness's prompts also scored 83.8%.

## Sources
- notes/items/arxiv-org-abs-2611-03434.md: Table 1; the SDK's 512k line count is unverified; no code, epsilon or iteration count released, not reproducible

## History
- 2026-11-16 b34: created from CLEO
