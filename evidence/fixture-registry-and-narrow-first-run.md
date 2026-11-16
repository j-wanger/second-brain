---
name: Register shared test data and run fixture changes narrowly first
kind: technique
attached_to:
  - {to: tests-own-their-data, as: technique}
---
Declare shared test data in one registry with a CI guard that every fixture is registered, and use an affected-spec runner so a fixture change runs its dependent specs before the full test matrix.

## Sources
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: fixes 1, 2 and 4 that landed after the incident

## History
- 2026-11-16 b11: created from The Test Suite Was the Incident
