---
name: Removing the action-preservation reward cut pass rate
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
---
Training the compressor without the action-preservation reward dropped pass@1 from 60.5% to 50.0%; a second pass on already-compressed trajectories had raised it from 56.0% to 60.5%.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Sec. III-C and ablation tables

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
