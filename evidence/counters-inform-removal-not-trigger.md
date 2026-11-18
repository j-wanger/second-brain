---
name: Rule effectiveness counters inform removal but never trigger it
status: dropped
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Tag only the rules a reflection implicates; remove a rule only when evidence shows it consistently misleads, since a heavily used rule can gather harmful tags yet help overall; soft-remove by default, and above 50 rules prefer update over add.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/implementations/prompts.py and skillbook.py (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
- 2026-11-18 f-b134: dropped (verifier b134, log 18455): a rival node for the policy bullet-use-counters already holds from the same repository (counters are evidence, never an automatic removal trigger; removal soft-deletes); the above-50-rules preference is a detail of the same prompt
