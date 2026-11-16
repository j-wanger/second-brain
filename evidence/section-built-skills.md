---
name: Build skills from listed sections so a treatment swaps one
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Build each skill from sections listed in a manifest, so a treatment can drop or override one section and one-section comparisons are cheap.

## Sources
- notes/items/blog-langchain-com-evaluating-skills.md: skill.yaml plus sections/<id>.md, joined by skill_render.py

## History
- 2026-11-16 b30: created from LangChain's Evaluating Skills
