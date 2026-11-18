---
name: Escape envelope tags inside file content
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
When code assembles an agent's step context as a tagged envelope, escape envelope tags appearing in file content, so a file cannot forge a sibling section such as rules or instructions.

## Sources
- notes/items/gh-fission-ai-openspec.md: openspec instructions prints task, rules, dependencies (each done or missing) and template tags
- sources/repos/Fission-AI__OpenSpec.md: references.ts flattens cloned repo text to one line without control or bidi characters and escapes only the envelope's own tags; a review gauntlet found and fixed the forgery path
- sources/repos/langchain-ai__open-swe.md: openswe/reviewer.py wraps attacker-controlled PR text in XML data blocks and neutralizes wrapper closing tags inside it; unmeasured
- sources/repos/open-inspect__background-agents.md: packages/github-bot/src/prompts.ts escapes embedded user_content tags in GitHub and Linear fields; review-thread file and diff context is not wrapped (unmeasured)

## History
- 2026-11-16 b57: created from OpenSpec
- 2026-11-17 b93: Sources line added from the OpenSpec repo study
- 2026-11-18 b137: Sources line from the open-swe repo study
- 2026-11-18 b146: Sources line from the Open-Inspect repo study
