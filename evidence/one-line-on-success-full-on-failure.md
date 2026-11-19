---
name: A check prints one line on success and everything on failure
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Wrap checks the agent runs so success prints one line and failure prints the full output, keeping passing checks out of context without hiding a failure.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the root quality command; no measurement
- sources/repos/jsdom__jsdom.md: repo study, AGENTS.md: always pass the min reporter, which prints one summary line for passing runs and full details for failures (unmeasured)

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post
- 2026-11-17 b83: Sources line added from tokenjuice
- 2026-11-17 f-b83: tokenjuice Sources line removed (verifier b83, log 12664): it compacts both success and failure output and clamps failures at 1200 characters, so it shares the topic, not the statement; its failure window is already on condense-command-output
- 2026-11-17 b131: Sources line from the HumanLayer monorepo study
- 2026-11-17 b134: Sources line from the jsdom repo study
- 2026-11-18 f-b131: humanlayer__humanlayer line removed (verifier b131, log 18155): the post describes this same repository's quality command, so the run-silent.ts line counts one design twice
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): check output shaped for the agent reader
