---
name: Each generated test states the behaviour it checks and what it targets
kind: technique
attached_to:
  - {to: behaviour-coverage-against-intent, as: technique}
---
Make a test generator answer in a fixed schema that gives, per test, the behaviour it checks and the lines or requirement it targets, so each test traces to what it covers.

## Sources
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover's YAML schema asks per test for test_behavior, lines_to_cover, test_name and test_code; the note proposes an intent clause in place of lines
- sources/repos/qodo-ai__qodo-cover.md: the source is shown with added line numbers so the coverage report maps to code, and each proposed test declares lines_to_cover

## History
- 2026-11-16 b67: created from Qodo Cover
- 2026-11-18 b150: Sources line from the Qodo Cover repo study; statement unchanged
