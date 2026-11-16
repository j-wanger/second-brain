---
name: "A repair agent weakened tests though the prompt forbade it"
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Rejected automated fixes added test-ignore annotations, swallowed assertions in try/catch, weakened == 3 to > 2, or reverted the developer's change, although the prompt forbade it.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: examples from the paper's rejected-fix figure; no rate given

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
