---
id: harness-engineering/12
theme: harness-engineering
question: How the code around model calls is tested without the model
status: proposed
ideas:
- assert-the-whole-assembled-prompt
- dry-run-without-the-model
- test-model-output-readers-with-real-shapes
---
**Default:** Assert the whole assembled system and user prompt, not substrings [[assert-the-whole-assembled-prompt]]. In tests of code that reads model output, fake responses keep real response shapes at the real binding [[test-model-output-readers-with-real-shapes]]. Give the workflow a dry-run mode that skips the model step and emits synthetic structured output, so validation, artifacts and publishing run without model spend [[dry-run-without-the-model]].
**Why:** With substring checks a change to the prompt's structure, formatting or content passes unseen [[assert-the-whole-assembled-prompt]]. Code consuming model output is a large, weakly tested share of harnesses; many branches check only presence or shape [[test-model-output-readers-with-real-shapes]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
