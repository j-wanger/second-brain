---
name: Agents could not be prompted to recognise a user's denial
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A typed "no" reached the agent as a generic tool refusal. In blind tests, every wording asking the agent to recognise it sent it into recovery, into the declined action; the fix treats any denial as the user's answer.

## Sources
- sources/repos/max-sixty__worktrunk.md: skills/wt-switch-create/rationale.md; number of tests and models not stated; Claude Code 2.1.173 to 2.1.316, to be re-verified

## History
- 2026-11-18 b139: created from the Worktrunk repo study
