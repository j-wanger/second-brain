---
name: Check command rules with PATH shims, which an absolute path bypasses
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Hold command rules with PATH shims that strip their own folder, cap re-entry, run the check, then exec the real binary; an absolute path to the binary bypasses them, so they remain advisory.

## Sources
- notes/items/arxiv-org-abs-2603-00822.md: src/contextcov_runtime/dispatcher.sh

## History
- 2026-11-16 b41: created from the ContextCov paper
- 2026-11-16 f-b41: attachment moved from guard-the-boundary-out-of-reach to enforce-advice-at-action-points (verifier b41, log 5691): a shim an absolute path bypasses is the skippable case; the statement keeps the bypass limit
- 2026-11-18 b152: Sources line from the ContextCov repo study
- 2026-11-18 f-b152: verifier b152 (log 20267): the same repository's same claim is already cited on this item: notes/items/arxiv-org-abs-2603-00822.md already cites the same runtime shim (dispatcher.sh); reSHARMA__ContextCov line removed; statement unchanged
