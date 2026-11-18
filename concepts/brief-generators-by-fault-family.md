---
name: Brief a test generator with fault families, not concrete faults
aliases: [fault-family taxonomy brief, knowledge ladder for test generators]
kind: pattern
parent: checker-sees-intent-not-code
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
status: dropped
demoted_to: brief-generators-by-fault-family
---
Applied to briefing a test or input generator: per fault family, say why it survives and what input exposes it, plus the input limit correct code survives. In one study this beat a plain prompt; concrete faults did no better.

## Implementations
- notes/items/arxiv-org-abs-2609-22220.md: the KernelBench checker study's taxonomy brief gives, per family, why it survives and what input kills it, plus the rule that the correct implementation must still pass

## History
- 2026-11-16 b56: created from the KernelBench checker study as a child of checker-sees-intent-not-code; it adds what to give the generator in place of concrete faults
- 2026-11-16 f-b56: statement adds the safe-input limit (verifier b56, log 8562): the rung that beat the plain prompt was the taxonomy plus the safe-input ceiling, not fault families alone; stated-validity-limit-cut-invalid-suites attached (log 8565)
- 2026-11-18 c: demoted to technique brief-generators-by-fault-family on checker-sees-intent-not-code: 'per fault family, say why it survives and what input exposes it' refines how to brief a test generator, whose inputs checker-sees-intent-not-code decides ('Give it intent and interface').
