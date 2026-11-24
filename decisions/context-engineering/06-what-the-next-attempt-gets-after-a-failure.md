---
id: context-engineering/6
theme: context-engineering
question: What the next attempt gets after a failure
status: proposed
ideas:
- verbal-reflection-on-failure
---
**Default:** A short diagnosis, written by the agent, of why the attempt failed, given alongside the raw log, not the log alone [[verbal-reflection-on-failure]].
**Why:** Without it, the agent repeats the same mistake or re-derives the same fix; a diagnosed tool flaw written into its description made later agents faster [[agent-rewritten-tool-description-faster]].
**Changes when:** The extra call does not pay: with information held equal, the lesson did not beat the transcript [[lesson-did-not-beat-transcript]]; then give the log alone. Storing the lesson for later runs is agent memory's decision.

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 6; ideas placed by the principles dry run (review/principles/)
