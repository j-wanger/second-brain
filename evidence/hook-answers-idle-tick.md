---
name: A hook answers idle watchdog ticks without a model call
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When the operator has the turn or background work is pending, a prompt-submit hook blocks an idle watchdog tick itself, since each tick is a full turn re-sending the whole conversation, about 300K tokens in a long session.

## Sources
- sources/repos/rladr-org__reviewer-agent.md: CHANGELOG entry for the stopContinue watchdog; the token figure is the changelog's estimate

## History
- 2026-11-18 b153: created from the reviewer-agent repo study
