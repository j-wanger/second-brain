---
name: A code-graph agent used a tenth of the tokens but answered worse than file exploration
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Over 31 repos, a code-graph agent scored 0.83 against 0.92 for plain file exploration, using about 1,000 against 10,000 tokens per question and 2.3 against 4.8 tool calls; on macro-heavy C it scored 0.58 against 1.00.

## Sources
- notes/items/gh-deusdata-codebase-memory-mcp.md: preprint section 4.1, both arms on one model; one author graded every answer by hand, no blinding stated; no task-success result; one repo per language

## History
- 2026-11-17 b84: created from codebase-memory-mcp
