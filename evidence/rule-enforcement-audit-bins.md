---
name: "Sort each written rule by what, if anything, holds it"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Audit each written rule into one bin: held by a tool covering the whole rule, held in part, needs a check nobody has written, needs judgment, or needs information the tool cannot see; the unwritten-check bin becomes the work list.

## Sources
- notes/items/arxiv-org-abs-2608-23550.md: the note's adaptation of the paper's bins, applied by hand once
- notes/items/arxiv-org-abs-2503-18666.md: the note's proposal: map each written ruling to trigger, predicate and enforcement, or mark it text only, to count agreements that depend on the agent remembering them
- notes/items/gh-resharma-contextcov.md: the note's tag set adds rules already held by a named tool and rules needing state across steps, so new checks do not duplicate guards (inferred)
- notes/items/arxiv-org-abs-2611-01043.md: four regions per rule: exact and tool-held; exact but read from prose with a tool checking the extracted fact; judgment only; uncovered

## History
- 2026-11-16 b33: created from When Do Not Is Not Deny
- 2026-11-16 b41: Sources line from AgentSpec
- 2026-11-16 b41: Sources line from the ContextCov repo
- 2026-11-16 b43: Sources line from Dependable Agents Need Hard and Fuzzy Rules; statement unchanged
