---
name: An auditor agent got frontier models to reproduce gold patches
aliases: [benchmark contamination probe]
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
Probing one public benchmark, an auditor agent got three frontier models to reproduce gold patches and sometimes task IDs; canary strings did not help because the source repositories carry none. A newer benchmark showed only weak familiarity.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: prompts not published; the weak familiarity supports relative comparison, not zero contamination

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
