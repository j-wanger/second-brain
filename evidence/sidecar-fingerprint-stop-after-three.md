---
name: Count identical tool calls in a sidecar file and stop the third
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Fingerprint each tool call by tool name plus exact input, count it in a sidecar file beside the transcript, and on the third identical call inject a STOP telling the agent to change approach or ask the user.

## Sources
- sources/repos/FailproofAI__failproofai.md: builtin-policies.ts, THRESHOLD = 3; a sidecar counter costs O(1) per call against rereading the transcript; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
