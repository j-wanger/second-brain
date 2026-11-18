---
name: The offline agent's only tools overwrite one shared memory block
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Give the offline agent and the answering agent one shared memory block (5000-character limit); the offline agent's only tools rewrite the whole block and end its pass, so it must copy over anything still useful.

## Sources
- sources/repos/letta-ai__sleep-time-compute.md: run_stateful_gsm_symbolic.py and prompts/system/sleep_time_base_aime.txt, rethink_memory and finish_rethinking_memory, no base tools (unmeasured)

## History
- 2026-11-18 b138: created from the sleep-time-compute repo study
