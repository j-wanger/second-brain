---
status: dropped
dropped_why: "verifier b82, log 12453: LLM-labelled stated purposes from differing populations are not evidence that agents build their own state instead of workspace helpers"
name: Agents rarely stated duplication removal or reuse as a refactoring purpose
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Agents' stated refactoring purposes were duplication removal 1.1% and reuse 4.6%, against 13.7% and 12.9% for humans; maintainability (52.5%) and readability (28.1%) dominated.

## Sources
- notes/items/arxiv-org-abs-2511-04824.md: section 5.3; the human baseline is a 2014 survey and the agent labels come from 2025 PR text, so populations and labelers differ

## History
- 2026-11-17 b82: created from the agentic refactoring study (arXiv 2511.04824 v2)
- 2026-11-17 f-b82: dropped (verifier b82, log 12453: LLM-labelled stated purposes from differing populations are not evidence that agents build their own state instead of workspace helpers)
