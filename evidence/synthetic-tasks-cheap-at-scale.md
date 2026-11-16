---
name: Synthesized bugs gave 50,137 tasks for about $1,360
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Building one environment per repository and synthesizing bugs in it produced 50,137 valid tasks from 128 repositories for about $1,360 in total.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith Table 1; the tasks trained SWE-agent-LM-32B to 40.2% on SWE-bench Verified
- notes/items/gh-swe-bench-swe-smith.md: repo README claims 52k instances over 250+ repo images and 40.2% on SWE-bench Verified; unchecked

## History
- 2026-11-16 b25: created from SWE-smith
- 2026-11-16 b28: Sources line added, from the SWE-smith repo; README counts differ from the paper table
