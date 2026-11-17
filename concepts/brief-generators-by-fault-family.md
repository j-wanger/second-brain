---
name: Brief a test generator with fault families, not concrete faults
aliases: [fault-family taxonomy brief, knowledge ladder for test generators]
kind: pattern
parent: checker-sees-intent-not-code
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Applied to briefing a test or input generator: describe each fault family, why it survives and what input exposes it. In one study this beat a plain prompt, and showing the concrete faults did no better.

## Implementations
- notes/items/arxiv-org-abs-2609-22220.md: the KernelBench checker study's taxonomy brief gives, per family, why it survives and what input kills it, plus the rule that the correct implementation must still pass

## History
- 2026-11-16 b56: created from the KernelBench checker study as a child of checker-sees-intent-not-code; it adds what to give the generator in place of concrete faults
