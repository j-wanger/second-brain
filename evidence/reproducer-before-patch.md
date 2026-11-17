---
name: A separate test agent writes a failing reproducer before the patch
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before patching, a separate test agent writes one standalone reproducer that raises an assertion error while the bug is present and exits 0 once fixed; its run on each patch is the patcher's feedback.

## Sources
- notes/items/gh-autocoderoversg-auto-code-rover.md: TestAgent in app/agents/agent_reproducer.py; the tester sees the issue and the real code

## History
- 2026-11-16 b53: created from the AutoCodeRover repo
