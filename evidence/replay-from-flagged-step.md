---
name: Replay a failed run from just before its flagged step
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Restore the environment to just before the step flagged as the first error, and prefix the prompt with the earlier actions, the error analysis and an instruction to continue with a corrected approach.

## Sources
- notes/items/arxiv-org-abs-2604-11641.md: CodeTracer replay/context_inject.py; the gain in Pass@1 on failed runs is shown only in a figure
- notes/items/arxiv-org-abs-2509-25370.md: AgentDebug setup_replay replays actions to the critical step and appends feedback to its observation, up to 5 retries; no released driver calls it
- sources/repos/NJU-LINK__CodeTracer.md: repo study of context_inject.py; one line per earlier step, actions cut to 120 characters, an instruction not to repeat earlier commands, at most 30 replay steps

## History
- 2026-11-16 b17: created from CodeTracer
- 2026-11-16 b50: Sources line from AgentDebug; statement unchanged
- 2026-11-17 b99: Sources line from the CodeTracer repo study
