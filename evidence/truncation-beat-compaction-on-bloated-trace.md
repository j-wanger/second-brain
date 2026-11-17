---
name: On one bloated trace, truncation recovered some success and compaction none
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
  - {to: learn-the-context-policy, as: evidence+}
---
After about 700k tokens of useless output were injected into a correct partial trace, clean continuation scored 70%, bloat 0%, compaction 0%, truncation 25%; the authors read compaction as losing in-progress reasoning.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: Appendix J Table 9; one problem picked out of 112 because bloat hurt it most, about 20 samples per condition

## History
- 2026-11-17 b73: created from ClayBuddy
