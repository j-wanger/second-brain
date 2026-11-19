---
name: Test with generated inputs and a checker, not fixed outputs
aliases: [property checking, oracle over expected values]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: checker-kind-follows-the-spec-form, as: technique}
---
Fixed expected outputs invite encoding whatever the code does, so the test becomes the maker's report. Generate inputs that reach interesting state and check an independent property or oracle.

## Sources
- notes/items/danluu-com-agentic-testing.md: quotes Yossi Kreinin; structured random inputs appeared in only 10 of 160 runs
- notes/items/gh-evalplus-evalplus.md: EvalPlus asks a model for complex or corner-case seed inputs, multiplies them by type-aware mutation, and takes expected outputs from the reference; seed choice is random, with no feedback loop
- notes/items/gh-dubzzz-fast-check.md: fast-check generates inputs biased toward small values and range edges (min, max, near zero), which is why it finds boundary bugs fast; failing inputs shrink to small counterexamples
- notes/items/red-anthropic-com-2026-property-based-testing.md: property-based testing as the vehicle: a property such as a round trip is checked over many generated inputs without knowing each right answer
- notes/items/arxiv-org-abs-2610-10610.md: edited functions must match the ground-truth version on five random inputs
- +1 more like these: notes/items/gh-pooriaarab-benchmark-test-weakening.md (held-out inputs from public inputs plus a private run seed; outputs from the reference)

## History
- 2026-11-16 b4: created from Dan Luu's agentic testing post
- 2026-11-16 b27: Sources line from EvalPlus
- 2026-11-16 b57: Sources line from fast-check
- 2026-11-16 b58: Sources line from the Anthropic red team property-based testing post; statement unchanged
- 2026-11-16 b63: Sources line from CABRA
- 2026-11-16 b67: Sources line from benchmark-test-weakening; statement unchanged
- 2026-11-19 f-b168: verifier b168 (log 22460): attached to checker-kind-follows-the-spec-form as technique: generated inputs checked against a property carry out the idea's property-check branch; kept on independent-verifier
