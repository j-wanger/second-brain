---
type: feature
name: "Ideas, findings and techniques kept apart"
project: second-brain
status: built
implemented_in: ["concepts/", "evidence/", "PROCESS.md", "scripts/lint.py"]
governed_by:
  - {concept: gate-writes-by-expected-lifespan, status: partial, how: "Gated by kind, not by expected use: the owner decided against a relevance filter.", check: "./sb lint"}
  - {concept: lesson-reach-needs-independent-cases, status: partial, how: "An idea needs two independent sources or the owner's signature; one source makes a finding or technique with a store_gap. Lint warns on every unsigned idea below two independent sources, counting attached evidence (A3); after the b176 pass 20 are flagged, held for the owner.", check: "./sb lint"}
  - {concept: note-is-a-bet, status: partial, how: "Most of a source becomes evidence, not ideas, but no later outcome retires an idea that proves useless.", check: "none"}
---
Only ideas that pass the admission test are concepts and carry sign-off; findings (measured results) and techniques (ways to carry an idea out) attach to ideas as evidence; a finding may instead attach to one technique it measures.

## Gaps
- gate-writes-by-expected-lifespan: Gated by kind, not by expected use: the owner decided against a relevance filter.
- lesson-reach-needs-independent-cases: the A3 count warns, it does not stop a resolver creating a one-source idea; 20 held ideas await the owner.
- note-is-a-bet: Few ideas per source, but no later outcome retires an idea that proves useless.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: the admission test (2026-11-18) gates ideas; consolidation is its own feature
- 2026-11-18 r3: updated from today's runs and process changes (findings may attach to one technique; independent sources counted by code per check-repo-double-ingest, lesson-reach-needs-independent-cases still partial)
- 2026-11-22 r: lesson-reach-needs-independent-cases: lint A3 warning added; 20 held after b176; stays partial
