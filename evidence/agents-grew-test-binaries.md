---
name: An agent-built repo grew 60 test binaries before a guard capped it
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
A repo built by many agents grew 60 test binaries, which its docs call a fundamental architectural mistake costing 2 to 3 minutes of link time; a deterministic CI guard now enforces exactly two.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: docs/test_architecture.md and ci_check_test_architecture.sh; agent authorship of the binaries is inferred

## History
- 2026-11-16 b34: created from the self-driving codebases post
