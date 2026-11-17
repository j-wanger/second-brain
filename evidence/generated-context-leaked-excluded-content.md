---
name: Generated context files leaked categories they were told to omit
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Context files an LLM wrote to hold only some content categories leaked content from excluded ones; a file meant as overview only held a full API specification.

## Sources
- notes/items/arxiv-org-abs-2610-21421.md: Sec. IV-B, admitted by the authors; confirmed by the note in one Zenodo sample file

## History
- 2026-11-17 b81: created from the AGENTS.md instruction-categories study
