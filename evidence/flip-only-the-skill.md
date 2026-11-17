---
name: Test one skill by flipping only its presence
aliases: [paired skill ablation]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To test one skill, hold model, harness, repo and task fixed, run each requirement with and without the skill in a fresh container, and classify the skill by an exact sign-flip test over the per-requirement paired deltas.

## Sources
- notes/items/arxiv-org-abs-2603-15401.md: 10 requirements per skill; pre-existing skill folders removed; one exposure timing (fully loaded at start), one run per arm
- notes/items/gh-obra-superpowers.md: Superpowers tests a skill like code: RED is a pressured subagent run without the skill, GREEN with it; cheaper wording micro-tests use five fresh samples per phrasing; no sign test stated

## History
- 2026-11-16 b30: created from the SWE-Skills-Bench paper
- 2026-11-16 b57: Sources line from Superpowers
