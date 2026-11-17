---
name: Check that a provider reads replayed reasoning by the prompt-token delta
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
  - {to: keep-own-reasoning-in-turn-history, as: technique}
---
To learn whether a provider reads reasoning replayed from earlier turns, compare prompt_tokens against a no-reasoning request with every other byte identical, plus a canary word. A 200 OK shows only that the field was accepted.

## Sources
- sources/repos/NousResearch__hermes-agent.md: evals/reasoning_replay; a gateway or chat template may drop the field

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
