---
name: "Ask for confidence after the run, over the full trace, without the outcome"
kind: technique
attached_to:
  - {to: confidence-from-outcome-records, as: technique}
---
To measure calibration, append a 0-100 self-assessment prompt to the agent's full conversation, tool calls included, after the run, and leave the task outcome out; an earlier prompt that stated the outcome was dropped.

## Sources
- sources/repos/princeton-pli__hal-harness.md: agents/taubench_tool_calling/tool_calling.py, the outcome lines commented out; the stated number is scored for calibration, not gated on; unmeasured

## History
- 2026-11-18 b149: created from the HAL harness repo study
