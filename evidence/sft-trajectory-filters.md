---
name: Filter fine-tuning trajectories by ending, judged fix and shape
kind: technique
attached_to:
  - {to: finetune-on-agent-trajectories, as: technique}
---
One pipeline dropped training trajectories that did not end in a submit, whose fix a model judge said misses its prompt, whose patch exceeded 40 lines or whose tool responses averaged over 600 tokens; such filters can drop useful cases.

## Sources
- sources/repos/allenai__SERA.md: default_pipeline.yaml judge prompt, postprocess.py submit check, filter.py PATCH_EDIT_MAX and TOOL_CALL_TOKEN_MAX

## History
- 2026-11-17 b112: created from the SERA repo study
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
