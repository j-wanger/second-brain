---
name: Bugs from reimplementing a function from its signature
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Remove a function body and have a model reimplement it from the signature, docstring and file context; rewrites that fail the tests become natural bugs.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: SWE-smith LM Rewrite; 35.0% yield at 3.93 cents per candidate; a 7B student trained on these resolved 8.8% against 9.2% for mirrored real fixes

## History
- 2026-11-16 b25: created from SWE-smith
