---
id: harness-engineering/10
theme: harness-engineering
question: What latency to work to, and how to schedule model calls to meet it
status: proposed
ideas:
- deliver-before-the-human-acts
- send-pre-turn-questions-at-arrival
- overlap-tool-work-with-generation
---
**Default:** Measure how soon the person acts after the trigger, and keep the agent's latency under it [[deliver-before-the-human-acts]]. When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival [[send-pre-turn-questions-at-arrival]].
**Why:** An automated fix or answer for a person has value only if it arrives before they start the work themselves [[deliver-before-the-human-acts]]. The pre-turn delay is then the slowest question, not the sum [[send-pre-turn-questions-at-arrival]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
- 2026-11-24: overlap-tool-work-with-generation placed here (new idea from web wave b183/b184)
