---
name: Filter fine-tuning trajectories by ending, judged fix and shape
kind: technique
attached_to:
  - {to: finetune-on-agent-trajectories, as: technique}
---
Before fine-tuning on agent trajectories, drop those that did not end in a submit, whose fix a model judge says does not address its prompt, whose patch changes more than 40 lines, or whose tool responses average over 600 tokens.

## Sources
- sources/repos/allenai__SERA.md: default_pipeline.yaml judge prompt, postprocess.py submit check, filter.py PATCH_EDIT_MAX and TOOL_CALL_TOKEN_MAX

## History
- 2026-11-17 b112: created from the SERA repo study
