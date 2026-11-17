---
name: Have a model judge the original tests, then add tests without removing any
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give a model the issue, the original test patch and its imports; it first judges whether the original tests cover the fix, then adds test functions, never removing originals. Sample one greedy plus several completions at temperature 0.99.

## Sources
- sources/repos/CUHK-Shenzhen-SE__UTBoost.md: UTGenerator/augtest/genTest.py; the prompt warns that an issue may describe the incorrect or the correct behaviour

## History
- 2026-11-17 b90: created from the UTBoost repo
