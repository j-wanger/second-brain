---
name: Validate schema-valid agent output again before writing it
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
After an agent's output passes its schema, check it again in code before any public write: picked labels must number at most 3, be unique and come from an allowlist, and text containing an @mention is refused.

## Sources
- sources/repos/astral-sh__uv.md: pull-request-labels.yml and diagnose-workflow-failure.yml; unmeasured

## History
- 2026-11-17 b115: created from the uv repo study
