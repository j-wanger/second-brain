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

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 b127: Sources line from the LocAgent repo study; statement unchanged
- 2026-11-17 f-b127: LocAgent Sources line removed (verifier b127, log 17706): LocAgent appends a turn demanding final output but does not restrict the round to output and done tools, and the line bundled two nudges the statement does not cover
