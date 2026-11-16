---
name: "Report each guard's fires and precision, not a bundle score"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Report each guard's fire count and precision separately rather than one score for the bundle; a guard that never fires, or whose fires are later overridden, is a removal candidate.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: the note's lesson from the per-gate audit
- notes/items/arxiv-org-abs-2608-23550.md: recommendation: log when each rule would have applied; the note adds that a tool-held rule that never fires in a month is a deletion candidate

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-16 b33: Sources line added from When Do Not Is Not Deny
