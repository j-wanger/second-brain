---
name: Map tool calls out and history back to the training format
kind: technique
attached_to:
  - {to: fine-tuned-model-sees-its-training-format, as: technique}
---
Map the model's tool calls to the host's tools and its submit to end of turn; in history, map host calls back to training names and rewrite results as in training: injected reminders stripped, training snippet format, training paths mapped.

## Sources
- sources/repos/allenai__sera-cli.md: src/sera/main.py map_tool_call, reverse_map_tool_call and result formatting; /testbed paths rewritten to the real working directory

## History
- 2026-11-17 b112: created from the sera-cli repo study
