---
name: Deferring tools cut tokens but the deferred ask tool went unused
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Deferring 19 of 27 tools behind a search bridge cut schema size 56% and tokens 7 to 23% per model, accuracy flat (0.923 against 0.916); structured asking fell from 18/18 to 7/18 once the ask tool was deferred.

## Sources
- sources/repos/NousResearch__hermes-agent.md: core_tool_deferral SUMMARY, 288 live runs, three models, scripted user replies credited; models still asked in plain text, ending the turn

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
- 2026-11-17 f-b100: detached from prompt-makes-asking-expected (verifier b100, log 14454): the drop is in use of a deferred tool, while models still asked in plain text; kept on small-always-loaded-layer
