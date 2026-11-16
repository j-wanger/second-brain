---
type: problem
name: agent-verification
aliases: [deciding when the output is correct]
---
How to decide that an agent's output is correct and when to stop iterating.

## Concepts
- independent-verifier: The checker must be independent of the maker
- quote-bound-judgment: A model's verdict must cite its evidence, checked by code
- bind-check-to-hash: A check holds only for the exact bytes it saw
- rule-based-test-selection: Pick tests by rule, each naming what it guards
- deterministic-baseline-first: Deterministic first: code before model judgment
