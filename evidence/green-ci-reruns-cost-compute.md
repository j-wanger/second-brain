---
name: Developers reran a tenth of green CI jobs, and reruns used a sixth of compute
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In 142,387 CI jobs, developers reran 11% of green jobs; greens started 51% of reruns; median wait before rerunning a green was 6.9 hours against 11.4 minutes after a red; reruns used 17.3% of compute, green reruns 8.2%.

## Sources
- notes/items/arxiv-org-abs-2509-14347.md: 81 projects of one industrial partner, 2018 to 2024

## History
- 2026-11-16 b41: created from the silent CI failures study
