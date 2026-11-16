---
name: Select tests by recorded coverage, with rules that run everything on doubt
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Rerun only tests whose recorded executed code changed, fastest first, and keep safety rules: new tests always run, last-failed tests always run, and a change of installed packages or interpreter runs everything.

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: testmon_core.py and its environment rows; named-test and filter options turn deselection off

## History
- 2026-11-16 b38: created from pytest-testmon
