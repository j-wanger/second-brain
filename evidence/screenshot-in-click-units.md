---
name: Scale a screenshot to the units clicks use
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Before sending a screenshot for the model to read, scale the captured region to CSS pixels, so coordinates in its reply line up with click targets and the image costs fewer tokens.

## Sources
- sources/repos/openai__skills.md: playwright-interactive SKILL.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenAI skills catalog repo study
