---
name: Showing the test writer the code lowered bug detection
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Generated tests detected few LLM bugs whether or not the writer saw the code, and fewer when it did; hiding the code still left a ceiling near 30%.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: base condition shows the code, RQ3 condition hides it; small Python tasks

## History
- 2026-11-16 b27: created from the traditional test criteria study
