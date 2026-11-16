---
name: Flag tests that fail on names the agent had to guess
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run tests with full tracebacks and flag those that fail by ImportError or AttributeError on names the agent would have to guess: such a failure judges a guessed interface, not a caught bug.

## Sources
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench appendix G validity refinements

## History
- 2026-11-16 b16: created from SWE-rebench
