---
name: Score maintainability by whether a weaker model can make the next change
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
  - {to: score-resumption-after-handoff, as: technique}
---
A strong model builds checkpoints 1-7 and a weak model builds checkpoint 8; the weak model's success on hidden tests scores how changeable the strong model's code was.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: SlopCodeBench post, a proposal not yet run
- sources/repos/humanlayer__advanced-context-engineering-for-coding-agents.md: second study: a frontier model writes the first N checkpoints and a weaker model tries N+1; still not run

## History
- 2026-11-16 b60: created from the HumanLayer context-engineering essays
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
