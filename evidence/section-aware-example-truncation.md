---
name: Trim long example files section by section, keeping every heading
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When a few-shot example exceeds its budget (8,000 characters), keep every section heading and drop trailing lines from the longest section bodies, instead of cutting the file from the end, which hid later sections.

## Sources
- sources/repos/mehedisresearch__AGIT-Template.md: api_prompts.py in the replication repo (unmeasured)

## History
- 2026-11-18 b140: created from the instruction-file study's replication repo
- 2026-11-18 f-b140: verifier b140 (log 19141): attached to assemble-one-shot-prompt-by-part instead of keep-loaded-context-small; the per-example budget sits in a one-shot generation prompt
