---
name: "Once a check enforces a rule, delete, shorten or keep its doc line"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
  - {to: knowledge-moves-between-layers, as: technique}
---
Once a lint rule run in the agent's session holds a convention, triage each doc line it covers: delete a mechanical rule, shorten a design-shaping one to a pointer in a file loaded only where it applies, keep the rest.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: doc-triage step of one skill; the companion bench supports dropping mechanical text and keeping a pointer
- notes/items/factory-ai-using-linters-to-direct-agents.md: the instruction file keeps the why, and each guideline names the rule ID that enforces it
- notes/items/gh-factory-ai-eslint-plugin.md: the note's rule that a check replacing a prose rule pays only if the prose is deleted; adding checks beside the prose adds load (unmeasured)
- sources/repos/clirimajeti__codemyrules.md: README default: mechanical rule only; design-shaping rule plus a folder-level pointer
- sources/repos/clirimajeti__eslint-pattern-rules.md: deletes each covered doc line, or shortens it to a pointer when the convention shapes code

## History
- 2026-11-16 b14: created from codemyrules
- 2026-11-16 b36: Sources line from Factory's lint plugin
- 2026-11-16 b35: Sources line added from Factory's linters post
- 2026-11-16 m-b35: History blocks from two lanes joined after the union merge
- 2026-11-16 b40: Sources line from Osmani's agent-file audit post
- 2026-11-16 f-b40: Sources line from addyosmani-com-blog-audit-your-agent-files removed (verifier b40, log 5855, 5856): grep-for-refusal and delete-in-the-changing-lane are the note's steps for a project, not Osmani's
- 2026-11-17 b119: Sources line from the codemyrules repo study; statement unchanged
- 2026-11-17 b119: Sources line from the eslint-pattern-rules repo study; statement unchanged
