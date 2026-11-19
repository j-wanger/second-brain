---
type: feature
name: "Resolver decides what enters the store"
project: second-brain
status: built
implemented_in: ["PROCESS.md", "MAP.md", "scripts/log.py", "scripts/find.py", "scripts/rules.py"]
governed_by:
  - {concept: capture-now-organize-later, status: met, how: "Resolvers only file items; hub formation, merging and consolidation are separate, later passes.", check: "manual"}
  - {concept: memory-index-retrieve-read, status: met, how: "Every item is resolved against the store at write time: MAP.md slugs plus ./sb find, candidates read in full, logged in candidates_checked, with one outcome (refine, attach, partial, new, merge, hold, none). Re-reading 381 repositories already held made 1 rival pair (not a duplicate) among 3,789 study-note items (check-repo-double-ingest); search at the moment of need did as well as every statement up front (exp-index-size, 2 runs per arm).", check: "./sb check_double_ingest"}
  - {concept: persist-state-before-context-loss, status: met, how: "Files and log lines are written after each source, so an interrupted lane leaves a usable store; lint --batch fails a planned source with no log line.", check: "./sb lint --batch b165"}
  - {concept: derive-from-raw-not-prior-summaries, status: gap, how: "Resolvers start from extractor files and open the note only for new, partial or statement changes; the notes are themselves summaries of papers and repos.", check: "none"}
  - {concept: keep-loaded-context-small, status: met, how: "The resolver loads MAP.md (701 words of slugs, no statements) and reads only candidate files; INDEX.md (12,905 words) is no longer loaded. exp-index-size: 19.5 against 16.5 of 21 expected outcomes, 7% fewer tokens; 2 runs per arm, the b51 index, one model.", check: "./sb score_planted review/runs/exp-index-size"}
  - {concept: abstain-when-unsupported, status: partial, how: "An item no idea covers is logged as hold, not attached by topic: lint fails an attach or refine whose store_gap says no idea covers it (R3, from b167). 10 of 20 sampled R3 flags on past lines were real errors (check-content-rules). Support is still a leading failure kind in verifier verdicts.", check: "sources/runs/check-content-rules.md"}
---
One resolver per batch lane reads the extraction files in order, finds candidates for each item with MAP.md and ./sb find, and writes exactly one outcome per item with a verbatim quote, running lint after every source.

## Gaps
- derive-from-raw-not-prior-summaries: resolvers lean on extractor text, and the research notes are summaries of the originals.
- abstain-when-unsupported: hold covers only items no idea covers; support failures stay common.

## Wanted demoted ideas
- dedupe-memory-at-write (technique on memory-index-retrieve-read): it decides the resolver's core move, checking for the nearest duplicate at save time and letting the writing agent decide the merge with the match named.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: from b7 the ingest agent is a resolver per lane working from extraction files; extraction is its own feature (two-stage-extraction)
- 2026-11-18 r3: updated from today's runs and process changes (MAP.md plus ./sb find replace INDEX.md: keep-loaded-context-small partial to met per exp-index-size; memory-index-retrieve-read cites check-repo-double-ingest; R3 hold action enforced under abstain-when-unsupported, still partial)
