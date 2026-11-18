---
name: A tab-delimited rendering of a rule store cut its tokens
kind: finding
attached_to:
  - {to: represent-prompt-data-for-the-model, as: evidence+}
---
Rendering a learned-rule store as tab-delimited text with internal metadata dropped, instead of markdown, gave 16-62% token savings; accuracy was not reported.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: CHANGELOG.md; no measurement setup stated, and the current code renders rules as XML, so the change appears superseded

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
