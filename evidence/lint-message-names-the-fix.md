---
name: A lint failure is a short order naming the replacement
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Write each check's failure message as a short order that names the exact replacement, such as "Use MetaError instead of Error", so the agent can fix the break from the message alone.

## Sources
- notes/items/gh-factory-ai-eslint-plugin.md: rule messages in the plugin and its post; no measurements reported
- notes/items/martinfowler-com-articles-harness-engineering-html.md: lint messages carry the fix; dependency-cruiser errors restate the layering rule, and a script summarises mutation results instead of dumping JSON (unmeasured)
- notes/items/openai-com-index-harness-engineering.md: lint error messages are written as remediation instructions for the agent, so the rule reaches it exactly when it breaks it
- sources/repos/Factory-AI__eslint-plugin.md: rule source, such as the strict-schema rule's message ending Add .strict() after the object definition; unmeasured
- sources/repos/disler__claude-code-hooks-mastery.md: the spec validator's failure message lists the missing sections, names the Edit tool to add them and says not to stop until all are present

## History
- 2026-11-16 b36: created from Factory's lint plugin
- 2026-11-16 b48: Sources line added from Böckeler's harness-engineering article
- 2026-11-16 b60: Sources line from Playwright MCP; statement unchanged
- 2026-11-16 b61: Sources line added from OpenAI's harness engineering post
- 2026-11-16 f-b60: Playwright MCP Sources line moved to tool-error-shows-correct-input (verifier b60, log 9284): tool-call errors that say how to fix the input, not a check naming a code replacement
- 2026-11-17 b93: Sources line added from the Factory lint plugin repo study
- 2026-11-17 b122: Sources line from the hooks-mastery repo note
