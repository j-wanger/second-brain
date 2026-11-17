---
name: "Tests written from the issue filtered agent patches at low recall"
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Filtering SWE-agent patches with tests generated from the issue before the fix raised precision to 65-92% at 30-41% recall: a strict gate that rejects many correct patches.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Sec 6.7

## History
- 2026-11-16 b55: created, from the Otter paper note
