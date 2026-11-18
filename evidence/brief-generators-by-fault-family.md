---
name: "Brief a test generator with fault families, not concrete faults"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Per fault family, say why it survives and what input exposes it, plus the input limit correct code survives. In one study this beat a plain prompt; concrete faults did no better.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: the KernelBench checker study's taxonomy brief gives, per family, why it survives and what input kills it, plus the rule that the correct implementation must still pass

## History
- 2026-11-18 c: demoted from idea brief-generators-by-fault-family: 'per fault family, say why it survives and what input exposes it' refines how to brief a test generator, whose inputs checker-sees-intent-not-code decides ('Give it intent and interface').
