---
name: Make the fault first, then a test that catches it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
From a short text concern, have a model write a realistic fault into the class, then have another write a test that fails on the fault and passes on the original, so a caught fault justifies each test.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: Meta's ACH, three Llama 3.1 70B agents, mainly privacy concerns from past faults
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: the post's account of ACH: a plain-text concern (messages reach the wrong audience) drives the fault generator; tests are prompted to fail on the mutant and pass on the original

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
