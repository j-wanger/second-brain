---
name: An adversarial review prompt with a material-only bar and calibration
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Build the review prompt from tagged blocks: an attack-surface list, a finding bar admitting material issues only, grounding rules (no invented files or lines, mark inferences), and calibration preferring one strong finding over several weak ones.

## Sources
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc prompts/adversarial-review.md; the repo has no evals
- sources/repos/openai__codex-plugin-cc.md: plugins/codex/prompts/adversarial-review.md: skeptical stance, per-finding confidence from 0 to 1, inferences stated, no findings allowed when the change looks safe (unmeasured)

## History
- 2026-11-16 b62: created, from the codex-plugin-cc repo
- 2026-11-18 b146: Sources line from the codex-plugin-cc repo study
