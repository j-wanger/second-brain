---
name: Planning tests before test code can leave fewer broken tests
aliases: [intention planning, test plan first]
kind: process
parent: null
theme: verification
io: {input: "the code or intent under test", operation: "list intended tests, each with a category, inputs and expected value, then write test code from the list", output: "a test suite with fewer broken tests"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
A model that writes tests can first list its intended tests, each with a category, inputs and expected value, then write the code. In one study this left fewer broken tests; its gain in bugs caught is unclear.

## Implementations
- notes/items/arxiv-org-abs-2610-32548.md: ObligBench's intention-planning prompt asks for a JSON list of intended tests before code; the writers also see the source
- sources/repos/LLM4SoftwareTesting__TestEval.md: targeted generation first asks for the conditions that make a numbered target line execute, then for a test meeting them, as two separate calls (the paper's measured gain is conditions-first-small-coverage-gain)
- sources/repos/openqodex__openqodex.md: a failure list is written before the tests, each test names the failure lines it guards, and entries are appended after each code-review round (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: before writing tests the test writer turns vague plan scenarios into named inputs and expected outcomes, and adds no scenario categories (failure handling, validation, edge cases) the unit does not build (unmeasured)

## History
- 2026-11-16 f-b56: created (verifier b56, log 8629): the b56 store_gap said no idea states planning a test's expected behaviour before writing test code, which makes the outcome new, not an attach to checker-sees-intent-not-code
- 2026-11-17 b78: conditions-first-small-coverage-gain (evidence+) attached from TESTEVAL; statement unchanged
- 2026-11-17 b97: refined with the TestEval repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenQodex repo study; statement unchanged
- 2026-11-24 b182: refined with the compound-engineering repo study; statement unchanged
- 2026-11-24 b184: scenarios-first-prompt-negligible-gain attached as mixed from a chain-of-thought unit-test prompting study; statement reworded 'is unmeasured' to 'is unclear', since a mutation-score comparison now exists and found no significant gain
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/2 (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md); reviewer-accepted wording (review/verification-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
