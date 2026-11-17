---
name: Shadow-replay production requests and judge blind against the incumbent
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Replay sampled production requests through candidate routers in a detached task, and have a judge compare real and shadow responses blind, with A/B order randomized and the offered tool definitions shown.

## Sources
- sources/repos/BerriAI__litellm.md: integrations/shadow_eval_logger.py; at most 16 concurrent pipelines; requests a candidate served are skipped

## History
- 2026-11-17 b89: created from the litellm repo note
