---
name: Inline skills into a one-shot prompt under a token cap
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Where the model cannot open skills on demand, inline skill files in order under a combined token budget (8000), drop skills past the cap, clip an oversized first skill with a truncated marker, and skip scripts and assets.

## Sources
- sources/repos/The-PR-Agent__pr-agent.md: skills_loader.py and agent_skills.md; single-shot calls make progressive disclosure unworkable there; unmeasured

## History
- 2026-11-17 b106: created from the PR-Agent repo study
