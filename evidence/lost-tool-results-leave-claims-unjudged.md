---
name: A transcript that lost tool results left every claim unjudged
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
On one agent transcript that kept 28 tool results and lost 12, a trace checker found 7 claims and gave all 7 insufficient evidence, none corroborated or contradicted.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md, a Gemini CLI transcript; one transcript

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note; the checker reported cannot-tell rather than guess on lossy logs
