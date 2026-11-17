---
name: "Repair broken generated tests with rules first, then bounded model rounds"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Fix broken generated tests with deterministic fix rules first, then a bounded number of model repair rounds, then drop what still fails to compile.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 3.2, 6 rules then up to 10 LLM rounds
- notes/items/gh-zju-aces-ise-chatunitest.md: rule-based repair of test name, package and imports first, then compile, then run under JUnit
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: RepairImpl.java renames the test class and fixes package and imports before model repair; a bare test method is wrapped in a class skeleton

## History
- 2026-11-16 b55: created, from the AdverTest paper note
- 2026-11-17 b73: Sources line from the ChatUniTest repo study
- 2026-11-17 b109: Sources line from the chatunitest-core repo study
