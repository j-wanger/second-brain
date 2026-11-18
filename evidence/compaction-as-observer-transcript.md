---
name: Summarize history as an outside observer's transcript
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compact once the prompt passes 28000 tokens: keep the system prompt, task and last 2 assistant turns verbatim, and summarize the rest from one tagged transcript in a single user message, so the summarizer acts as an outside observer.

## Sources
- sources/repos/cooperbench__CooperBench.md: agents/default.py and models/litellm_model.py; the prompt also forbids inventing line counts or contents not seen; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
