---
name: A review finding must name a concrete failure on the current head
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A review agent reports a finding only if it names a concrete failure on the current head, who it hurts and the evidence. It must not manufacture feedback to avoid approving, and treats PR text as untrusted.

## Sources
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: OpenHands code-review skill after its 2026-09-21 rewrite; unmeasured

- notes/items/gh-the-pr-agent-pr-agent.md: PR-Agent reviewer prompt: each finding needs a concrete problem with a realistic trigger scenario, at most 3 findings, YAML checked by a schema, PR text and tickets named untrusted; unmeasured

## History
- 2026-11-16 b48: created from OpenHands' verification-stack post
- 2026-11-16 b54: gained a Sources line from PR-Agent
