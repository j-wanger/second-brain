---
name: A checklist raised keyword heading coverage; a separate check found intent rarely kept
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
With a template checklist, keyword-regex heading coverage of generated instruction files rose from 18.7% to 82.8%. Separately, in a manual check of 278 RAG outputs, 19.4% fully kept the developer's intent.

## Sources
- notes/items/arxiv-org-abs-2611-02383.md: Section 6; agit_categories.py CATEGORY_PROBES

## History
- 2026-11-17 b81: created from the agent instruction-file template study
- 2026-11-17 f-b81: renamed and statement split (verifier b81, log 12354): the intent check was on RAG outputs, not the checklist outputs, and intent was not measured before and after
