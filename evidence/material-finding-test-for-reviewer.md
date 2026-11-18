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
- notes/items/arxiv-org-abs-2606-15689.md: each finding carries a concrete failing input, which the note says makes a blocking finding checkable and turnable into a test (unmeasured)
- sources/repos/OpenHands__extensions.md: the code-review skill in the extensions registry; approve when no material finding remains; unmeasured
- sources/repos/omnara-ai__omnara.md: examples/pr-review-agent/agent.yaml: say what goes wrong and when, ask or leave out an unsure finding, keep at most 10 comments, and treat PR text as material, not instructions

## History
- 2026-11-16 b48: created from OpenHands' verification-stack post
- 2026-11-16 b54: gained a Sources line from PR-Agent
- 2026-11-17 b82: Sources line from the LLM code review bake-off
- 2026-11-17 b101: Sources line from the OpenHands extensions repo
- 2026-11-18 b145: Sources line from the Omnara repo study; statement unchanged
