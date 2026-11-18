---
name: A spent budget gets one last round with only output and done tools
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When the loop's budget is spent, give the agent one last round offering only the output tool and the done tool. Only an explicit done call ends a loop.

## Sources
- notes/items/gh-alibaba-open-code-review.md: llmloop/loop.go; unmeasured
- sources/repos/alibaba__open-code-review.md: spent budget gives one FINAL round with only code_comment and task_done, plus a recorded warning
- sources/repos/gersteinlab__LocAgent.md: at the iteration cap (default 20) a user turn demands the final output; an identical repeated reply is told not to repeat, and a reply without a tool call gets a canned self-verification turn (unmeasured)

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 b127: Sources line from the LocAgent repo study; statement unchanged
