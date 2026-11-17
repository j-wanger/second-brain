---
name: At lower effort the agent reported success on a partial fix
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In one worked example, at medium effort the agent fixed a crash and reported success, scoring 14/100; at xhigh it traced the path, found a fallback that also crashed, and fixed both, scoring 100/100 ($0.12 against $0.41).

## Sources
- notes/items/surgehq-ai-blog-benchmarking-coding-agent-harnesses.md: Surge AI worked example; one case

## History
- 2026-11-16 b54: created from Surge AI's harness benchmark
