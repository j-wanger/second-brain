---
name: "Base-prompt reruns: small same-day noise, larger drift across days"
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Repeated runs of one base prompt gave a same-day noise band of +/-.007 and cross-day drift of .028; a 48-hour provider drift dropped the same prompt from .87 to .65 on one benchmark.

## Sources
- notes/items/arxiv-org-abs-2611-01135.md: Sec. 4 and 6.3

## History
- 2026-11-16 b19: created from the prompt-search null-result paper
