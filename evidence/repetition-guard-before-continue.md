---
name: Abort a repetition-dominated turn before auto-continuing it
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Before the harness nudges a length-cut turn to continue, check the output: if verbatim repeats of 60 or more characters cover at least half of a fragment of 400 or more characters, abort the turn with a clear error.

## Sources
- sources/repos/NousResearch__hermes-agent.md: agent/repetition_guard.py; one incident delivered a 60k-character turn as 31 messages; unmeasured

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
