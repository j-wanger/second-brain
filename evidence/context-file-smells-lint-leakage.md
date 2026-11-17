---
name: A model flagged most agent context files as restating linter rules
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In 100 repositories' agent context files, a model flagged 62% as restating linter rules (93% precision on one author's check; linter config never read, recall unmeasured). Conflicting instructions: 57% precision.

## Sources
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: the smells paper the post links, sections IV-V, as summarized in the note
- notes/items/arxiv-org-abs-2606-15828.md: the paper itself, Table II: 62 lint hits at 93% and conflicts at 57% after one author's check, recall never measured; 91 of 100 files had a smell; the detector never read the linter config

## History
- 2026-11-16 b40: created from Osmani's agent-file audit post
- 2026-11-16 b59: Sources line from the smells paper itself; statement unchanged
- 2026-11-16 f-b59: name and statement reworded (verifier b59, log 9033): the detector never read the linter config, so 'already enforced' was assumed, not shown
