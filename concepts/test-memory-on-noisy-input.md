---
name: Test memory on noisy user input, not only clean dialogues
aliases: [realistic noise in memory benchmarks]
kind: pattern
parent: null
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: test-under-users-conditions, type: borrows_from, why: "both put the users' hard conditions into the test; that one is about CI environments and flakes"}
  - {to: evaluate-memory-over-time, type: supports, why: "both widen what a memory test exercises beyond one clean snapshot"}
status: dropped
demoted_to: test-memory-on-noisy-input
---
Test a memory system on dialogues with realistic user noise, such as omitted details, a switch back to an earlier request, a briefly contradicted then corrected preference, another language or slang.

## Implementations
- sources/repos/PolarisLiu1__PERMA.md: PERMA's dataset generator gives each dialogue one sampled noise type, through the technique sample-one-noise-type-per-dialogue (unmeasured)

## History
- 2026-11-17 f-fix-b103: created (verifier fix-b103, log 15279): no idea covered testing memory under realistic noisy input, as b102's store_gap said; sample-one-noise-type-per-dialogue moved here from test-under-users-conditions
- 2026-11-18 c: demoted to technique test-memory-on-noisy-input on test-under-users-conditions: 'Test a memory system on dialogues with realistic user noise' carries out 'Do not make the test environment kinder than the users' ... Inject the hard condition in tests' for memory tests; one source (PERMA).
