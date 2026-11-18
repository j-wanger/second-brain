---
name: "Test memory on noisy user input, not only clean dialogues"
kind: technique
attached_to:
  - {to: test-under-users-conditions, as: technique}
---
Test a memory system on dialogues with realistic user noise, such as omitted details, a switch back to an earlier request, a briefly contradicted then corrected preference, another language or slang.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: PERMA's dataset generator gives each dialogue one sampled noise type, through the technique sample-one-noise-type-per-dialogue (unmeasured)

## History
- 2026-11-18 c: demoted from idea test-memory-on-noisy-input: 'Test a memory system on dialogues with realistic user noise' carries out 'Do not make the test environment kinder than the users' ... Inject the hard condition in tests' for memory tests; one source (PERMA).
