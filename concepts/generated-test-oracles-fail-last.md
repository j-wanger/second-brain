---
name: Generated tests fail last at the oracle, so build test generation as a pipeline
aliases: [LLM test generation pipeline, wrong oracles, test repair loop]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: supports, why: "a generated test can run cleanly yet assert a wrong expected value, so its quality has to be measured, not assumed from it passing"}
---
Model test generation works better as a pipeline than one prompt: repair failing tests and feed surviving mutants back over rounds. What repair cannot fix is the oracle: most unrepairable generated tests assert a wrong expected value.

## Implementations
- notes/items/arxiv-org-abs-2506-02954.md: MutGen summarizes the method's intent, repairs compile and assertion failures with separate prompts, and lists surviving mutants in the prompt for four rounds

## History
- 2026-11-16 f-fix-b51: created (verifier fix-b51, logs 8305, 8307): the f-b50 store_gap said no idea covers how test-generation pipelines are built or where their oracles fail, which makes the outcome new; survivor-feedback-test-generation-scores and unrepairable-generated-tests-wrong-oracles restored and attached here
