---
name: A labeller's low-confidence items point at prompt gaps
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Have a model labeller emit a confidence and a reflection field with each label; during prompt development, read the low-confidence labels to find dimensions the prompt leaves underspecified.

## Sources
- notes/items/anthropic-com-research-measuring-agent-autonomy.md: `<confidence>` and `<reflection>` tags; the authors report it reliably exposed underspecified prompt dimensions (qualitative)

## History
- 2026-11-17 b76: created from Anthropic's Measuring AI agent autonomy in practice
