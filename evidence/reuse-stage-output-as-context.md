---
name: Reuse an earlier stage's output as context for later prompts
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Keep the per-file summaries an earlier step produced and insert each above its file's patch in later prompts, giving later stages a prior analysis with no additional model calls.

## Sources
- sources/repos/The-PR-Agent__pr-agent.md: metadata.md and pr_processing.py, the describe step's summaries reused by later tools; unmeasured

## History
- 2026-11-17 b106: created from the PR-Agent repo study
