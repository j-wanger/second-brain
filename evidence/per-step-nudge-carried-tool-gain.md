---
merged_into: per-step-tool-reminder-raised-solve
name: The per-step reminder, not the tool-making instruction, carried the gain
kind: finding
attached_to:
  - {to: write-tools-during-the-task, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
On 50 SWE-bench problems with one model: no tool creation 62.0%, tool-creation prompt only 64.0%, prompt plus a per-step reflection nudge 76.0%. One sample each; 62% to 76% is 7 problems, untested for significance.

## Sources
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent Table 4, Sonnet 4.5; the variance caveat is the note's

## History
- 2026-11-16 b54: created from Live-SWE-agent
- 2026-11-16 m-b51: merged into per-step-tool-reminder-raised-solve (same Live-SWE-agent Table 4 finding, already created by b53 from the other note of the same paper)
