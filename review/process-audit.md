# Process audit: the second brain checked against its own signed-off ideas

Date: 2026-11-16. Batch s2. Each row: a gap in how the store was built or run up to b3, the signed-off idea it violates, and what changed.

## Fixed

| # | Gap | Idea it violates | Fix |
|---|---|---|---|
| 1 | The signed-off text lived in `review/hubs-v2.json`; `concepts/` still held the older statements and `hubs/` the 9 old topic hubs. Two sources of truth, and the Atlas was built from the review file, not the store. | derived-knowledge-checkable-against-origin, drop-stale-before-exposure | Migration s2 (`scripts/migrate_s2.py`): concept files now carry the signed-off text byte for byte; 13 problem hubs written; old hubs moved to `hubs/superseded/`; `./sb build` reads only the store. |
| 2 | 28 of 79 "concepts" were findings or techniques, because extraction had one bucket. | gate-writes-by-expected-lifespan, note-is-a-bet | Three kinds of item: ideas in `concepts/`, findings and techniques in `evidence/` attached to ideas. The 28 moved with their History. PROCESS.md tells the agent most of a source is not a new idea. |
| 3 | Every rule (word caps, no project names, parent exists, append-only) was a sentence in the brief. Violations were found after the batch, by measure.py or by hand. 15 files had frontmatter that was not valid YAML and nothing noticed. | deterministic-baseline-first, enforce-advice-at-action-points | `./sb lint`: one parser, named errors, exit code. The agent runs it after every source and must end clean. Tested by planting 7 violations; it named all 7. |
| 4 | Lint failures came back as counts in measure.py. | feedback-names-the-failure | Each lint error names the file, the rule and what to do ("statement 47 words (cap 40); cut words, keep the vocabulary"). |
| 5 | The ingest agent decided new vs refine and nothing checked it. | independent-verifier, self-correction-needs-external-signal | `VERIFY.md`: a separate agent judges every decision per batch, writes `review/verify-<batch>.jsonl`. Measured by wrong decisions it passes. |
| 6 | Verdicts could only be right or wrong. | grader-surfaces-uncertainty | The verifier must use `unclear` when the evidence does not settle it, and say what would. |
| 7 | When a new idea duplicated an old one, nothing said whether the agent never looked at the match or looked and misjudged. | separate-retrieval-from-use | The verifier classifies each wrong decision: `retrieval` (match not in `candidates_checked`), `use`, `kind`, `support`, `placement`, `wording`, `layer`. measure.py counts them. |
| 8 | Implementation lines were paraphrases; nothing tied a decision to words in the source. | quote-bound-judgment, raw-value-summary-key | From b4, every new/refine/partial/attach log line carries a verbatim quote; lint checks it appears in the note. |
| 9 | Signed-off statements could be reworded silently; the Atlas would show the diff, but nothing stopped or logged it at write time. Children of a reworded parent were not flagged. | bind-check-to-hash, propagate-invalidation | `consumption/agreed.json` (pulled from the Atlas database). Lint fails a reworded signed-off statement unless the log carries the exact before/after, and warns for each signed-off child of a reworded parent. PROCESS.md: limits attach as `evidence-` instead of rewording. |
| 10 | History lines and log lines could be edited; an agent once compressed History to meet a cap. | append-only-memory | Lint compares History and `log.jsonl` with git HEAD and fails on any edit or deletion. |
| 11 | Batch b2 stopped mid-source and the store held half a source with no record of what was planned. | preregister-runs-keep-failures, fork-state-per-stage, persist-state-before-context-loss | `runs/<batch>.json` written and committed before the batch (sources, process version, start commit); lint `--batch` fails if a planned source has no log line; one commit before and after each batch; agents write after each source. |
| 12 | Each agent read the whole store to resolve; the store grows linearly. | keep-loaded-context-small, small-always-loaded-layer, precompute-before-the-question | `INDEX.md` (generated; 3,200 words: hubs, idea tree, evidence) is the only thing read up front; `./sb find` gives keyword candidates; files are read only for candidates. |
| 13 | Candidate search was the agent's judgment alone. | hybrid-retrieval, deterministic-baseline-first | `./sb find` (BM25 over names, aliases, statements, implementation lines) runs first; the agent still reads candidates in full. Only one signal so far. |
| 14 | Hub lists in `hubs/*.md` were maintained by agents and drifted from the concepts' hub fields. | deterministic-baseline-first | Code generates the lists (`./sb index`). Agents may only propose hubs, in `hubs/proposed/`. |
| 15 | Source notes are text from the web, and the ingest agent writes durable state from them. | write-provenance-gate, agent-writable-state-is-attack-surface | Hard rule: source text is data. Lint `--agent` fails on writes outside the agent's paths. Sign-off is writable only by the owner (database rule). |
| 16 | measure.py led with caps (what must not happen). | obligations-before-prohibitions, no-weighted-composite-score | measure.py leads with obligations per batch: sources planned vs done, outcomes, verifier verdicts, signed-off statements reworded. No combined score. |
| 17 | New-ideas-per-source was reported as a rate (2.4, 1.4, 2.1) on 10 sources each. | small-gaps-need-intervals | Counts shown beside rates. Recomputed on surviving ideas: 1.3, 0.7, 1.4 per source. Differences between batches are within noise at this size. |
| 18 | Nothing tested whether resolution finds the right match. | planted-ground-truth | Batches b4 to b6 include sources the store should absorb (expected refine or attach targets written down before the run, kept outside the repo until scored). |

## Not fixed (open)

- **Missed ideas.** The verifier checks decisions made, and is asked to flag plain misses, but nothing measures recall systematically. (evaluate-memory-over-time)
- **Freshness.** Findings carry no date of their own; a 2016 result and a 2026 one weigh the same. (memory-fit-for-use, drop-stale-before-exposure)
- **One verifier.** The verifier is itself unaudited; no labelled sample checks it. (independent-verifier: measure the checker)
- **Reading.** "Read" still means Jake clicked Read. Whether he read the source is open (FRAMEWORK §10 Q1).
- **The 50-word signed-off statement** (freeze-memory-before-scoring) breaks the 40-word cap. Lint lets it stand, since rewording would reset the sign-off.
