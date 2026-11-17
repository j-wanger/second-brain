---
name: Summarize the old head, keep the newest tail under half the budget
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When chat history passes a token budget (default 1024), keep the newest messages under half the budget verbatim, summarize the older head with a model, recurse up to depth 3, and run it in a background thread.

## Sources
- sources/repos/Aider-AI__aider.md: history.py and base_coder.py; the summarizer falls back across models; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
