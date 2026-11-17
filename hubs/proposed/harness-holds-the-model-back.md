---
type: problem
name: harness holds the model back
---
When a harness prescribes how a capable model must work (fixed procedures, stages, pushed reminders), the model does worse than it would with raw data, tools and room to investigate, and nothing shows the structure is the cause.

## Ideas that would sit under it
- dont-prescribe-the-investigation (prescribed procedure underperforms free investigation for a capable model)
- pull-status-not-pushed-nudges (status pushed at fixed intervals hurt where a tool the agent pulls from helped)

## Checked against
Closest existing hub, context-budget: "When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs." That sentence is about what the window holds, not about prescribed procedure or pushed status constraining the model. Also checked the rejected proposal scaffolding-outlives-its-model (verifier b5, f7): that one was about aids outliving the model they were written for, judged covered by store-fills-with-the-wrong-things and context-budget; this one is about structure holding back the current model, whether or not it ever helped an older one.

## History
- 2026-11-16 f-b61: written (verifier b61, log 9444): b61's store_gap said no hub names harness structure holding a capable model below what it reaches alone, but no proposal was written
