---
name: Let only the agent's diff cross into an unmodified grading image
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run the agent in a disposable container with history stripped; pass only its diff to the official, unmodified grading image, so grading knows nothing of how the patch was made.

## Sources
- sources/repos/hyang0129__onlycodes.md: adr-0005-verbatim-grading.md; removed about 565 lines of custom grading code
- sources/repos/open-compass__AgentCompass.md: the agent's workspace is never graded; only its patch is collected and applied in a fresh environment built from the task image and reset to the base commit (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-18 b145: Sources line from the AgentCompass repo study; statement unchanged
