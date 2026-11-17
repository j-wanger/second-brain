---
name: Code returned inside JSON scored lower than markdown
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Asked to return code inside a JSON tool call instead of markdown, all four models scored lower over 5 runs on 133 problems; strict mode did not help, and one model made no syntax errors yet still scored lower.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-08-14 code-in-json post; single attempt, whole-file output; one model dropped only 0.4 points, within the margin of error for 5 trials

## History
- 2026-11-17 b87: created from the aider repo note
