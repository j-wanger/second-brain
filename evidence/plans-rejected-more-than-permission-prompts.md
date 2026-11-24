---
name: In Claude Code field use, users approve 97% of permission prompts but reject 39% of plans presented for approval
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
In one coding agent's field use, users approved 97% of individual permission prompts, a 3% rejection rate, while they rejected 39% of plans the agent presented for approval.

## Sources
- sources/web/claude-com-blog-auto-mode-default-in-claude-code.md: the vendor's own figures in a post promoting its classifier; no method or period given; rejection rate does not show whether a prompt was read

## History
- 2026-11-24 b189: created from Anthropic's auto mode blog post, against fixed-boundary-over-approvals
