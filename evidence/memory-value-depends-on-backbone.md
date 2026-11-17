---
name: A memory's value depends on the backbone that builds and uses it
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Scoring memories from one WebShop pool with Claude, not gpt, nearly doubled each arm (langmem 41 to 79, letta 14 to 73); on AppWorld one reflective memory rose 74 to 86 on Sonnet but fell 56 to 32 on gpt.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: webshop_retrieval-hijack and the AppWorld Sonnet 5 comparison; n=50, one build per backbone; each reflector wrote rules about where its own backbone failed

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
