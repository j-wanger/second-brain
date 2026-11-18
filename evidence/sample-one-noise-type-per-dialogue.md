---
name: Sample one realistic noise type per generated dialogue
kind: technique
attached_to:
  - {to: test-under-users-conditions, as: technique}
---
When generating test dialogues, sample one noise type per conversation: none at 0.25, and at 0.15 each omitted information, a context switch, a briefly contradicted then corrected preference, foreign language, or slang.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: code/src/complete_dataset_generator.py

## History
- 2026-11-17 b102: created from the PERMA repo
- 2026-11-17 f-b102: moved from planted-ground-truth to test-under-users-conditions (verifier b102, log 14676): sampling realistic noise injects the users' hard conditions into the test; it does not hide labelled items in filler
- 2026-11-17 f-fix-b103: moved from test-under-users-conditions to the new idea test-memory-on-noisy-input (verifier fix-b103, log 15279): sampling noise into benchmark dialogues fixes no flake and hides no failure class
