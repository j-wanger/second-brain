---
name: A model tier may clear rule denies, but its failure never loosens them
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
An optional model-judge tier may clear deterministic regex denies, but a failed review never loosens the regex result.

## Sources
- notes/items/gh-failproofai-failproofai.md: src/hooks/semantic/combine.ts
- sources/repos/FailproofAI__failproofai.md: evaluator.ts returns degraded on no transport, timeout, HTTP error, malformed body or an unpinned model, keeping the regex result; every evaluation is logged with per-question probabilities

## History
- 2026-11-16 b45: created from the failproofai study
- 2026-11-17 b93: Sources line added from the failproofai repo study
