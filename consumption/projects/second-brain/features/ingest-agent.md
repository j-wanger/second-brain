---
type: feature
name: "Resolver decides what enters the store"
project: second-brain
status: built
implemented_in: ["PROCESS.md", "scripts/log.py", "scripts/find.py"]
governed_by:
  - {concept: capture-now-organize-later, status: met, how: "Resolvers only file items; hub formation, merging and consolidation are separate, later passes.", check: "manual"}
  - {concept: memory-index-retrieve-read, status: met, how: "Every item is resolved against the store at write time: ./sb find plus INDEX candidates, read in full, logged in candidates_checked, with one outcome (refine, attach, partial, new, merge, none).", check: "./sb measure"}
  - {concept: persist-state-before-context-loss, status: met, how: "Files and log lines are written after each source, so an interrupted lane leaves a usable store; lint --batch fails a planned source with no log line.", check: "./sb lint --batch b165"}
  - {concept: derive-from-raw-not-prior-summaries, status: gap, how: "Resolvers start from extractor files and open the note only for new, partial or statement changes; the notes are themselves summaries of papers and repos.", check: "none"}
  - {concept: keep-loaded-context-small, status: partial, how: "The resolver reads INDEX.md up front and only candidate files after; INDEX is now 13,181 words.", check: "./sb measure"}
  - {concept: abstain-when-unsupported, status: partial, how: "store_gap and none exist, but support is still a leading failure kind in verifier verdicts.", check: "./sb measure"}
---
One resolver per batch lane reads the extraction files in order, finds candidates for each item, and writes exactly one outcome per item with a verbatim quote, running lint after every source.

## Gaps
- derive-from-raw-not-prior-summaries: resolvers lean on extractor text, and the research notes are summaries of the originals.
- keep-loaded-context-small: INDEX.md read up front has grown to 13,181 words.
- abstain-when-unsupported: store_gap is rare and support failures stay common.

## Wanted demoted ideas
- dedupe-memory-at-write (technique on memory-index-retrieve-read): it decides the resolver's core move, checking for the nearest duplicate at save time and letting the writing agent decide the merge with the match named.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: from b7 the ingest agent is a resolver per lane working from extraction files; extraction is its own feature (two-stage-extraction)
