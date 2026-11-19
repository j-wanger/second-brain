---
name: Pass web pages to the agent as cleaned, capped Markdown
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before a fetched web page enters context, extract the main article, convert it to Markdown, drop empty links and extra whitespace, and in search results cut each page to 5000 characters.

## Sources
- sources/repos/badlogic__pi-skills.md: brave-search search.js and content.js (Readability, Turndown); unmeasured

## History
- 2026-11-17 b115: created from the pi-skills repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
