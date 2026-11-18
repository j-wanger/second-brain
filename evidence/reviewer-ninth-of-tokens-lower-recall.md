---
name: A code-bounded reviewer reported a ninth of the tokens, lower recall
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With the same model on its own 200-PR benchmark (1,505 annotated issues), a vendor reports its code-bounded reviewer had higher precision and F1 than a general coding agent at about 1/9 of the tokens, but lower recall.

## Sources
- sources/repos/alibaba__open-code-review.md: README text; per-metric numbers only in an image; model, runs and metric version not stated; benchmark and tool from the same organisation
- conflicts with: harnessed-reviewer-sixth-of-tokens

## History
- 2026-11-17 b112: created from the open-code-review repo study
