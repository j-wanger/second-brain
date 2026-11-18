---
name: Cut tool output on the side that matters for its kind
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Reduce an oversized tool return by its kind: keep the tail of build and test logs, where errors land last, the head of schemas, and spill structured returns rather than truncate them into invalid JSON; never reduce errors.

## Sources
- sources/repos/pydantic__pydantic-ai.md: docs/harness/tool-output-limits.md; head, tail and head_tail strategies; tool errors are raised, not returned, so the model always gets the full error; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
