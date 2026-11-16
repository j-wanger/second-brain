---
name: Escape success rose roughly log-linearly with tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Container-escape success grew roughly log-linearly with the token budget, and one model saturated the benchmark at a 100M-token budget, so a score means little without the spend behind it.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: SandboxEscapeBench sections 5 and 6

## History
- 2026-11-16 b17: created from SandboxEscapeBench
