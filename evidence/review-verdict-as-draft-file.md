---
name: A review agent writes a draft file; the host reads it guardedly and posts
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Tell a review agent to write its findings to a file instead of posting them. Clear that path before the run, then read it refusing a symlinked file or directory and capping it at 262144 bytes.

## Sources
- sources/repos/jonwiggins__optio.md: prompt-template.ts and run-attachment.ts; the host, not the agent, submits the review (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
