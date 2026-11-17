---
name: Strip harness-injected blocks before classifying a request
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before classifying a request, strip harness-injected reminder and environment blocks and the agent client's system text, so plumbing does not drive the decision; a turn that strips to empty falls back to the last real ask.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router README and complexity_router.py; the routed request keeps its original content

## History
- 2026-11-17 b89: created from the litellm repo note; injected text is not the user's ask
