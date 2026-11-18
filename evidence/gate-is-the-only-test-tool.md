---
name: "Make the verifying gate the agent's only test tool"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Remove raw test-runner access and give the agent one test tool that runs the suite through the gate and returns a gate-written claim to report verbatim; the tool never raises, so a tool error cannot read as tests passed.

## Sources
- sources/repos/veriker__relyable.md: relyable/verdicts/agent_tool.py (unmeasured)

## History
- 2026-11-18 b162: created from the relyable repo study; the agent cannot self-assert a test outcome because it never sees one the gate did not derive
