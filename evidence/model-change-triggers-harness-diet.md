---
name: "In one setup, a model change prompts a review of scaffolding"
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
One setup logs tool use, prompts and sessions with async hooks and, at session end, suggests harness optimization after 5 skill runs or whenever the model changed, treating a model change as a reason to review scaffolding.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: templates/claude-hooks/meta_logging.json, tools/meta_opt/check_ready.sh; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; a model change triggers a scaffolding review
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
