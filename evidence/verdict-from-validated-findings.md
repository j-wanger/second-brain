---
name: Compute the review verdict from validated findings by a fixed policy
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Set the verdict by a fixed policy over validated findings: any Validated gives BLOCK, else any Downgraded gives COMMENT, else APPROVE; the stage that writes the prose cannot change it.

## Sources
- notes/items/arxiv-org-abs-2608-25730.md: PRGuard section 4.5

## History
- 2026-11-16 b33: created from the verdict-diagnosis PR review paper
