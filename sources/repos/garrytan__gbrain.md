---
repo: garrytan__gbrain
url: https://github.com/garrytan/gbrain
commit: 2a6b2604c62d0bdb28fb78d8fdf7108b16b0e640
studied: 2026-11-16
files_read: [README.md, docs/architecture/RETRIEVAL.md, docs/eval-bench.md, docs/eval/ANSWER_PACKET_RESULTS.md, docs/eval/READING_NOTES_RESULTS.md, docs/eval/TIME_AWARE_RETRIEVAL_RESULTS.md, docs/takes-vs-facts.md, docs/contradictions.md, docs/memorable-agents.md, docs/guides/compiled-truth.md, docs/guides/brain-first-lookup.md, docs/guides/checkpoint-compaction.md, docs/guides/ambient-recall.md, src/core/context/corpus-segments.ts, src/core/think/prompt.ts, src/core/think/temporal-context.ts]
---
A self-hostable long-term memory ("brain") for agents: markdown pages plus a Postgres/PGLite index with hybrid keyword, vector and graph retrieval, an LLM synthesis layer, and hooks that capture and rehydrate context around harness compaction; it ships a large, preregistered eval record including negative results.

## Items

### 1. finding: On LongMemEval-S retrieval (strict recall_all@5, 470 questions) hybrid search scored 93.40% without reranker and 95.53% with it; adding LLM multi-query expansion dropped it to 54.26%, and autocut 0.35 to 80.64%.
file: `docs/eval-bench.md`
> | A1 hybrid, reranker off, autocut off (like-for-like row) | **93.40%** (439/470) | 98.72% | 4.90 | +0 / −0 | 403/430 |
> | A2 hybrid + reranker (`voyage:rerank-2.5`), autocut off | **95.53%** (449/470) | 99.79% | 4.89 | +18 / −8 | 412/430 |
> | A3 hybrid + LLM multi-query expansion, legacy weighting (`--expansion`) | **54.26%** (255/470) | 84.89% | 5.00 | +3 / −187 | 231/430 |
> | A4 the default that shipped before v0.48.4.0 (reranker on, autocut 0.35) | **80.64%** (379/470) | 99.36% | 2.36 | +16 / −76 | 344/430 |
file: `docs/eval-bench.md`
> identical), k=5, embedder `openai:text-embedding-3-large` at 1536 dims
>   through one content-addressed embedding cache (every arm after A1 ran with
>   0 misses, so all arms fused byte-identical vectors), single run, 0 errors
>   in every arm.
limits: single run; retrieval only, no reader model; k=5; text-embedding-3-large at 1536 dims; 30 abstention questions excluded; knob decisions made on 430 questions outside a seed-42 dev slice; ceiling at k=5 is 99.4%.

### 2. finding: Replacing full retrieved sessions with query-selected excerpts hurt answering: 48/60 vs 53/60 on a frozen holdout, zero improvements, five regressions, paired difference -8.3 points, bootstrap CI [-16.7, -1.7].
file: `docs/eval/ANSWER_PACKET_RESULTS.md`
> The frozen 60-question holdout had **zero improved answers and five worsened
> answers**. Full sessions scored **53/60 (88.3%)**; the excerpt packet scored
> **48/60 (80.0%)**.
file: `docs/eval/ANSWER_PACKET_RESULTS.md`
> The paired accuracy difference was -8.3 percentage points. Its seeded 95%
> question-bootstrap interval was **[-16.7, -1.7] percentage points**. This describes
> question-sampling uncertainty only, not reader or judge variability. Six holdout
> pairs had byte-identical prompts; one of those still flipped from correct to
> incorrect.
limits: 60-question holdout; CI covers question sampling only, not reader or judge variability; one flip happened with byte-identical prompts, so not all five losses are attributable to excerpting; tested presentation, not retrieval.

### 3. finding: Asking the reader to take notes over intact evidence before answering raised LongMemEval accuracy by 7.8 points (49 wins, 10 losses, CI [+5.0, +10.8]) in a GPT-4o replication; transferred to GBrain's reader, 308/361 to 324/361.
file: `docs/eval/READING_NOTES_RESULTS.md`
> The primary combined contrast improved by **7.8 percentage points**, with
> **49 judged wins and 10 losses**. Its paired 95% bootstrap interval was
> **[+5.0, +10.8] percentage points**.
file: `docs/eval-bench.md`
> The completed
>   [GBrain results](eval/READING_NOTES_RESULTS.md) improved from 308/361 to
>   324/361 under automated judging, with source-verified wins, grading caveats
>   and nine truncated notes responses.
limits: pinned GPT-4o snapshot with the authors' prompt builder and grader for the replication; GBrain transfer has grading artifacts and nine truncated responses; explicitly not a production-default recommendation.

### 4. technique: The synthesis prompt carries a "Current date:" line just before the question and a date attribute on every retrieved page, with an instruction to resolve relative time words against the page's own date.
file: `src/core/think/prompt.ts`
> Dates: the user message gives the current date. A <page date="YYYY-MM-DD"> attribute is the date that page's content is about or was written. Resolve relative time words in a page ("yesterday", "last week", "two months ago") against that page's date, and relative time words in the question against the current date.
file: `src/core/think/prompt.ts`
> ? [`Current date: ${opts.currentDate}`, `Question: ${opts.question}`]

### 5. finding: That date frame raised judged accuracy on seven sealed LoCoMo conversations from 74.2% to 88.2% (+14.0, CI [+11.8, +16.2], 229 wins / 33 losses) with retrieval unchanged; filtering retrieval by parsed time range lost (0 wins / 11 losses).
file: `docs/eval/TIME_AWARE_RETRIEVAL_RESULTS.md`
> **Held-out verdict — date frame in `think`: pass.** On the seven sealed LoCoMo
> conversations (1,399 paired questions) judged accuracy rises from 74.2% to
> 88.2% (+14.0 pts, clustered 95% CI [+11.8, +16.2], 229 wins / 33 losses);
> every conversation improves; temporal questions 27 → 199 of 221; retrieval is
> identical.
file: `docs/eval/TIME_AWARE_RETRIEVAL_RESULTS.md`
> | full partition | LME-S | 59 | 0 / 11 | −0.101 [−0.150, −0.056] |
file: `docs/eval/TIME_AWARE_RETRIEVAL_RESULTS.md`
> The range is not selective on these haystacks: 48% of distractor sessions fall
> inside the parsed range, and 39 of 135 gold sessions fall outside it
limits: 1,399 paired questions across seven sealed conversations, clustered CI; LongMemEval-M sealed confirmation pending; time-scope arms are development data on 59 questions with a range.

### 6. finding: Turning on relationship (graph) retrieval raised mean R@5 on 145 relationship questions from 0.6626 to 0.7241, better on 45 of 435 question runs and worse on none.
file: `docs/architecture/RETRIEVAL.md`
> (gbrain v0.48.4.0, three ingestion
> orders, fixed-denominator P@5) measured the 145 relationship questions two ways.
file: `docs/architecture/RETRIEVAL.md`
> One switch, `search.relational_retrieval`, over a
> shared index with everything else held fixed: mean R@5 rose from **0.6626 to
> 0.7241**, better on 45 of 435 question runs and worse on none
file: `docs/architecture/RETRIEVAL.md`
> The refresh found that the older headline
> (P@5 49.1%, "+31.4 points over graph-disabled") was not a graph-only effect and
> used metric helpers since corrected; do not cite it.
limits: 240-page Opus-generated corpus; three ingestion orders; the older headline is marked superseded; "None of this predicts accuracy on a different corpus."

### 7. technique: Before harness compaction a hook banks the raw pre-compaction window to a content-addressed, secret-scanned segment file within a 3s deadline; facts are harvested asynchronously and brain:// links are re-injected after compaction.
file: `docs/guides/checkpoint-compaction.md`
> - `gbrain hook compact` (PreCompact, bootstrap-installed) writes the
>   since-last-boundary window to `<corpus>/<session>.seg-<hash24>.txt` INSIDE
>   its 3s deadline — before any IPC.
file: `src/core/context/corpus-segments.ts`
>  *   - Segment filename = `<sessionId>.seg-<sha256_24(redactedText)>.txt` —
>  *     PURELY content-addressed, no ordinal. A retry of identical content maps
>  *     to the same name (idempotent; a stale `.ingested` sidecar on that name
>  *     means the same bytes were already extracted — a correct skip, never a
>  *     collision).

### 8. instance: Retrieval is placed at session boundaries (session start, after compaction, heartbeat) with token-budgeted packs rather than on every message; the docs state an observed shape but give no number (unmeasured).
file: `docs/guides/ambient-recall.md`
> The bottleneck for a long-lived agent is not retrieval quality — the corpus
> answers well when asked. It is **placement**: the misses come from moments when
> no question fires.
file: `docs/guides/ambient-recall.md`
> Observed shape: per-message retrieval beyond `entity` cards adds latency faster
> than insight; session-start packs and post-compaction rehydration are nearly
> pure win.

### 9. instance: Memory pages split into a rewritten "compiled truth" summary and an append-only evidence timeline; per-turn hot facts are promoted nightly into attributed cold "takes" (unmeasured).
file: `docs/guides/compiled-truth.md`
> Every brain page has two zones: compiled truth (current synthesis, rewritten as
> evidence changes) and timeline (append-only evidence trail, never edited).
file: `docs/takes-vs-facts.md`
> - **Bridge:** Dream cycle `consolidate` phase promotes hot facts → cold takes nightly

### 10. instance: Agents rarely use a memory MCP server unless told it exists, so setup writes a brain-first block into CLAUDE.md/AGENTS.md with a per-turn rule hook (unmeasured).
file: `README.md`
> `gbrain setup <harness> --instructions-only` tells the agent the brain is there; agents seldom call an MCP server nobody told them about. It writes the [brain-first block](docs/guides/setup.md#brain-first-instructions) into `~/.claude/CLAUDE.md` or Codex's `AGENTS.md`
