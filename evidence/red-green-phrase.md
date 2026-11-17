---
name: Ask for red/green TDD so each test is seen failing first
status: dropped
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Append "use red/green TDD" to a task: the agent writes a test, sees it fail, then implements. Skipping the red step risks a test that already passes.

## Sources
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: red/green TDD chapter; practitioner experience, unmeasured

## History
- 2026-11-16 b54: created from Willison's agentic engineering patterns
- 2026-11-16 f-b54: dropped (verifier b54, log 8093): test-admission-gate already holds the fail-first technique, and measure-checker-on-a-panel names failing the unfixed state as the weak check; Willison moved there as a Sources line
