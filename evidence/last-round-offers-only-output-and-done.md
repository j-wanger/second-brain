---
name: A spent budget gets one last round with only output and done tools
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When the loop's budget is spent, give the agent one last round offering only the output tool and the done tool. Only an explicit done call ends a loop.

## Sources
- notes/items/gh-alibaba-open-code-review.md: llmloop/loop.go; unmeasured

## History
- 2026-11-16 b36: created from the ocr repo
