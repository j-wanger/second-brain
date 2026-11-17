---
name: Token-level compression of tool output raised steps and cost
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Token-level compression (LLMLingua-2) of coding-agent tool output raised steps 111% and total tokens 172% and dropped pass@1 7 pp: shorter outputs per call, a longer and worse run.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Tables I-V, on Qwen

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
