---
name: Give surrounding code as signature stubs, not source
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Put test files and the repository tree into the prompt as function signatures extracted by regex, each written as a stub with an ellipsis body, instead of their full source.

## Sources
- sources/repos/commit-0__commit0.md: agent_utils.py builds "def name(args) -> T: ..." lines; unmeasured

## History
- 2026-11-17 b120: created from the Commit0 repo study
