---
type: feature
name: "Repo study with code-checked excerpts"
project: second-brain
status: built
implemented_in: ["STUDY.md", "scripts/excerpts.py", "sources/repos/"]
governed_by:
  - {concept: quote-bound-judgment, status: met, how: "Every item carries excerpts copied from named repo files; code checks each excerpt verbatim, every heading number against the excerpts, and a limits line on findings.", check: "./sb excerpts"}
  - {concept: derive-from-raw-not-prior-summaries, status: met, how: "Study agents read the cloned repo itself at a recorded commit, not the earlier project-specific notes. For 381 of 730 studied repositories an older note existed; re-reading them made 473 items cite both notes and no rival items, now counted as one source (check-repo-double-ingest). Whether study notes corrected the older notes is untested.", check: "./sb excerpts"}
  - {concept: derived-knowledge-checkable-against-origin, status: partial, how: "Each item points to a file path and commit; code proves the excerpt exists, not that it supports the claim (a sample review of 197 items found 0 unsupported).", check: "./sb excerpts"}
  - {concept: content-keeps-its-trust-tier, status: partial, how: "Repo text is data and agents may only read; the rule is in the brief, and the sandbox, not a tool restriction, stops writes and network.", check: "none"}
---
Agents study cloned repositories read-only and write study notes whose items each carry verbatim excerpts from repo files; code checks every excerpt, number and limits line before the notes are ingested.

## Gaps
- derived-knowledge-checkable-against-origin: support of claim by excerpt is checked by sample review, not code.
- content-keeps-its-trust-tier: read-only is a brief rule; study agents keep a general shell.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r3: updated from today's runs and process changes (derive-from-raw-not-prior-summaries cites check-repo-double-ingest: double citations, not rival items; status unchanged)
