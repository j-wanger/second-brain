---
name: A model change prompts a review of scaffolding for deletion
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Async hooks log every tool use, prompt and session; at session end a check suggests harness optimization after 5 skill runs, or whenever the model changed, since a model bump makes existing scaffolding a deletion candidate.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: templates/claude-hooks/meta_logging.json, tools/meta_opt/check_ready.sh; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; a model change triggers a scaffolding review
