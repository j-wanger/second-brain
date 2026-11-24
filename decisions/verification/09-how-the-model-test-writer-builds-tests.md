---
id: verification/9
theme: verification
question: How the model test writer builds tests
status: proposed
ideas:
- generated-test-oracles-fail-last
- plan-tests-before-test-code
---
**Default:** Build model test generation as a pipeline, not one prompt: intent summary, repair, survivor feedback [[generated-test-oracles-fail-last]]. The writer first lists its intended tests, each with a category, inputs and expected value, then writes the test code [[plan-tests-before-test-code]].
**Why:** The authors rank the intent summary first and survivor feedback last; most unrepairable generated tests had wrong oracles [[generated-test-oracles-fail-last]]. Planning first left fewer broken tests in one study; whether it catches more bugs is unmeasured [[plan-tests-before-test-code]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
