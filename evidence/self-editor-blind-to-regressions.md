---
name: A self-editing agent predicted its fixes poorly and its regressions barely
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
A harness-editing agent's own predictions of its edits' effects reached fix precision 33.7 percent and recall 51.4, but regression precision 11.8 and recall 11.1: it barely foresaw what its edits broke.

## Sources
- notes/items/arxiv-org-abs-2604-25850.md: Agentic Harness Engineering tables; single seed, no confidence intervals
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo study, section 4.4.2: about 5x random for fixes, 2x for regressions

## History
- 2026-11-16 b17: created from Agentic Harness Engineering
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
