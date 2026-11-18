---
name: "A rejected proposal keeps the old text, but a provider error fails the run"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Check a proposed program structurally before use and keep the current source when it fails. Let provider errors always propagate, so a dead API key fails the run instead of silently keeping unchanged text for the whole run.

## Sources
- sources/repos/cmpnd-ai__skilled-proposer.md: the code proposer requires source that parses and defines a class with a forward method (unmeasured)

## History
- 2026-11-17 b119: created from the skilled-proposer repo study
