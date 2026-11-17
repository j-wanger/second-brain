---
repo: garrytan__gbrain
url: https://github.com/garrytan/gbrain
commit: 2a6b2604c62d0bdb28fb78d8fdf7108b16b0e640
studied: 2026-11-16
files_read: [README.md, docs/architecture/RETRIEVAL.md, docs/eval-bench.md, docs/eval/ANSWER_PACKET_RESULTS.md, docs/eval/READING_NOTES_RESULTS.md, docs/eval/TIME_AWARE_RETRIEVAL_RESULTS.md, docs/takes-vs-facts.md, docs/contradictions.md, docs/memorable-agents.md, docs/guides/compiled-truth.md, docs/guides/brain-first-lookup.md, docs/guides/checkpoint-compaction.md, docs/guides/ambient-recall.md, src/core/context/corpus-segments.ts, src/core/think/prompt.ts, src/core/think/temporal-context.ts, docs/research/README.md, docs/research/t-mem-2026-09-24/results.md, docs/research/t-mem-2026-09-24/postmortem.md, docs/research/answer-evidence/compendium.md, docs/eval/BRAINBENCH.md, docs/eval/ATTENDANCE_RECALL_EVALUATION.md, docs/eval/CORE_MEMORY_PREREGISTRATION.md, docs/eval/decisions/p4-heldout-core-2026-10-06/README.md, docs/eval/decisions/p4-heldout-pressure-2026-10-05/README.md, docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md, docs/incidents/2026-05-20-lsd-cost-explosion.md, docs/incidents/RETRIEVAL_MAXPOOL_INCIDENT.md, docs/guides/memory-trust.md, docs/guides/sub-agent-routing.md, docs/guides/windowed-reads.md, docs/guides/core-memory.md, docs/guides/skillopt.md, docs/guardrails.md, docs/ethos/THIN_HARNESS_FAT_SKILLS.md, docs/designs/MINIONS_AGENT_ORCHESTRATION.md, src/core/search/evidence.ts, src/core/context/pressure.ts, src/core/persistence/large-page-guard.ts, src/core/budget/budget-tracker.ts, src/core/skillopt/validate-gate.ts, src/core/guardrails.ts, src/core/trust/tier.ts, test/brainbench-floors.test.ts]
deepened: 2026-11-16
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

### 11. finding: A 20-case reproduction of T-Mem's released code did not reproduce its answer gain: full Scene + Horizon 14/20 retrieved, 9/20 correct; no-Horizon 14/20, 10/20; raw-dialogue baseline 13/20, 10/20 (paper: 74.81% vs 52.62%).
file: `docs/research/t-mem-2026-09-24/results.md`
> | Full Scene + Horizon | 14/20 (70%) | 9/20 (45%) |
> | No Horizon, retaining Scene | 14/20 (70%) | 10/20 (50%) |
> | No Scene or Horizon, retaining raw-dialogue retrieval | 13/20 (65%) | 10/20 (50%) |
file: `docs/research/t-mem-2026-09-24/results.md`
> The paper reports 74.81% full versus 52.62% without Scene/Horizon on all 401 Cognitive cases. Its released Plus runner instead skips the described hierarchical items/persona/reranker cascade, defaults to RRF 30 rather than 60, and constructs memory with access to the test query. The query-containing scene ranked first in 18/20 full-arm cases and all 20 raw-dialogue-only cases.
limits: 20 cases selected before inference spanning only nine base conversations; GPT-4.1-mini construction, GPT-4o reader, Gemini-2.5-Flash judge, one judgment per answer; the judge made visible attribution mistakes, including the sole scored loss; not a replication of the paper's Table 4.

### 12. idea: Prove a memory research claim with a small, faithful, matched end-to-end comparison before building a production adaptation, and score construction reliability, target retrieval and final-answer quality separately, since gains in one do not carry to the next.
file: `docs/research/t-mem-2026-09-24/postmortem.md`
> 1. Validate a research claim before investing in a production adaptation. A completed matched comparison is more useful than another green implementation milestone.
> 2. Separate construction reliability, target-memory retrieval and final-answer quality. Improving one does not prove improvement in the next.
> 3. Inspect actual contexts and judge reasoning. A stored query can dominate retrieval, and an automated judge can reject an answer that recalls the right fact.
file: `docs/research/t-mem-2026-09-24/postmortem.md`
> No complete real feature-on retrieval score was obtained. Passing code tests and isolated cue-generation checks did not establish a retrieval improvement.

### 13. finding: A notice telling the agent to save facts before compaction raised judged accuracy on a sealed long-conversation benchmark from 51.7% to 63.0% (+11.3 points, CI [+8.3, +14.4]) with a small window; evidence saved 39.6% to 60.7%, cost per correct answer +5%.
file: `docs/eval/decisions/p4-heldout-pressure-2026-10-05/README.md`
> | B − A′ ≥ +3.0 points, cluster bootstrap CI lower bound above 0 | **+11.3 points**, 95% CI [+8.3, +14.4] (51.7% → 63.0%) |
file: `docs/eval/decisions/p4-heldout-pressure-2026-10-05/README.md`
> 460 paired questions across 23 conversations: one of the 24 sealed
> conversations was dropped at its shard cap, so its 20 questions are not in
> either arm.
file: `docs/eval/decisions/p4-heldout-pressure-2026-10-05/README.md`
> | Cost per question | $0.679 | $0.870 (+28%) |
> | Cost per correct answer | $1.315 | $1.381 (+5%) |
> | Evidence saved (a fact saved while a gold session was live) | 39.6% | 60.7% |
limits: claude-sonnet-5-5 only, run once by the custodian; one of 24 conversations dropped; about 96% of sessions reached the agent with unknown dates, so the temporal and event-ordering rows are measured under missing dates; 309 compaction segments got no notice before compaction.

### 14. technique: The save-before-compaction notice fires when the context window is about 80% full (or growing fast), at most once per compaction segment, and only when the `remember` tool is callable on that surface.
file: `src/core/context/pressure.ts`
>  * Context-pressure warning: when a session's context window is about 80%
>  * full, the next turn carries one notice telling the agent to save what
>  * matters now with `remember` + `items`, before compaction drops it.
file: `src/core/context/pressure.ts`
>  * the serve (DB-plane config plus whether `remember` is callable on its
>  * surface); the harness side measures fill and fires at most once per
>  * compaction segment.
file: `docs/guides/core-memory.md`
> - When a session's context is about 80% full, or sooner when it is growing
>   fast (two more turns the size of the last one would reach the automatic
>   compaction point), the next prompt carries one notice telling the agent to

### 15. finding: Loading a standing-preferences page into every session instead of retrieving it failed its preregistered gate: +4.6 points on claude-sonnet-5-5 but −2.4 on gpt-6.1-sol, whose instruction following fell from 91.1% to 85.7%.
file: `docs/eval/decisions/p4-heldout-core-2026-10-06/README.md`
> | claude-sonnet-5-5 | 56 of 56 | 86.8% | 91.4% | +4.6 | [−0.4, +10.7] |
> | gpt-6.1-sol | 56 of 56 | 88.1% | 85.7% | **−2.4** | [−5.4, +0.3] |
file: `docs/eval/decisions/p4-heldout-core-2026-10-06/README.md`
> - gpt-6.1-sol, instruction following: 91.1% → 85.7% (−5.4 points). This is
>   the drop that fails the gate.
file: `docs/eval/decisions/p4-heldout-core-2026-10-06/README.md`
> The failure is gpt-6.1-sol on instruction following: with the standing
> instructions loaded at the top of every session, it followed them less often
> than when it found the same page by retrieval.
limits: 56 preference and instruction questions from 14 sealed BEAM-100k conversations; claude-opus-5-5 and claude-fable-5-1 stopped at budget caps (32 and 28 of 56); CIs for both full models cross zero; the cause is a lead, not tested.

### 16. finding: Learned retrieval feedback from ratings improved NDCG@10 by +2.04 on one sealed corpus (CI [+1.03, +3.28]) but −0.12 on LoCoMo (CI [−1.02, +0.61]), so it shipped off by default; the pass rule was resolved after results were known and is recorded as a decision.
file: `docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md`
> | world-v1 relational (72 sealed base questions) | +2.04 | [+1.03, +3.28] | 38 / 5 | beats the exposure-frequency arm (−1.50); cold-start subgroup +1.44; the `advises` category drops 2.0 points (6 rows from 3 base questions) |
> | LoCoMo (7 sealed conversations) | −0.12 | [−1.02, +0.61] | | CI includes 0: **fails**; cold-start subgroup −3.0 (16 rows) |
file: `docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md`
> Garry resolved it on 2026-10-05, after the sealed results were known: **reading 1**. Feedback ships with
> `feedback.enabled=false` and `feedback.implicit=false` (opt-in, explicit ratings only). Because the reading was chosen
> after the result, it is recorded here as a decision, not as a preregistered outcome.
limits: oracle ratings at λ = 0.1; aggregates only from the custodian; the gate reading was chosen after results; the implicit-citation arm (E2) was not run on sealed data.

### 17. finding: Automatically closing a person's old employer when a newer single-value relation appeared made wrong closures 3 of 3 times (now-precision 0.943 to 0.913), because a regex cue read advisory roles as job starts; the rule now records proposals for a user to accept.
file: `docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md`
> | Wrong closures | 3 of 3 applied closures wrong (seed 11: 0, seed 13: 2, seed 17: 1) | 0 | fail |
> | Now-precision | 0.943 → 0.913, Δ −0.029, CI [−0.086, 0] | lower bound ≥ −0.01 | fail |
file: `docs/eval/decisions/p3-retrieval-feedback/VERDICTS.md`
> Decision, as preregistered: `dream.single_value.mode` defaults to `propose`. Closures for declared types are recorded
> as proposals (`gbrain edge-proposals list`) and nothing is written to pages until a user accepts one or sets the mode
> to `apply`.
limits: three seeds on one phrasing set with a test pack; no model calls; the cause was traced to one regex alternative.

### 18. finding: Packing the recall budget query-first made 9 of 11 page-evidence questions complete versus 1 of 11, but lost a forced fact-focused case; separately, conditional query expansion kept complete evidence on 31 of 48 questions versus 46 for the original query.
file: `docs/eval/ATTENDANCE_RECALL_EVALUATION.md`
> | Page-evidence questions | 11 | 1 | 9 | 8 / 0 |
> | Fact-focused controls | 3 | 3 | 3 | 0 / 0 |
> | Forced query-first fact-risk probe | 1 | 1 | 0 | 0 / 1 |
file: `docs/eval/ATTENDANCE_RECALL_EVALUATION.md`
> At result limit five, the 48 answerable questions retained complete evidence in
> 46 original-query cases, 29 always-expand cases and 31 conditional-expand cases.
> Conditional expansion gained one case and lost sixteen against the original
> query.
file: `docs/eval/ATTENDANCE_RECALL_EVALUATION.md`
> The questions are synthetic development fixtures, not a held-out semantic
> retrieval benchmark. Repeated budgets and related fixtures are not independent
> user questions.
limits: 16 synthetic development cases, keyword fallback with no provider calls; measures retained evidence, not answer accuracy; the expansion result is 672 cells over 56 questions and does not cover every expansion method.

### 19. finding: A brainstorm command estimated at $0.96 cost $50.71 (53×) on a large brain: a sampler returned 1,985 pages instead of 12, the judge prompt reached 2,989,338 tokens against a 1M limit, and zero ideas reached the user.
file: `docs/incidents/2026-05-20-lsd-cost-explosion.md`
> 1. **Estimated cost: $0.96** (2×12 = 24 crosses × 4 ideas + judge)
> 2. **Actual cost: $50.71** — 53× over estimate
> 3. **Token usage:** 4,906,011 input + 2,399,239 output = 7.3M total tokens
> 4. **Far set pulled 1,985 pages** instead of the configured 12
> 5. **Generated 15,868 raw ideas** across the crosses (vs expected ~96)
> 6. **Judge phase failed:** 2,989,338 tokens exceeded Claude Sonnet's 1M context limit
> 7. **Zero ideas surfaced to the user** — complete failure
file: `docs/incidents/2026-05-20-lsd-cost-explosion.md`
> 2. **Cost estimators must account for actual data cardinality, not just configured parameters.** The estimate used `m=12` but the real far set was `|prefixes|`.
> 3. **Every LLM-calling function needs a budget.** This isn't just a brainstorm problem — it's an architectural gap in any system that makes variable numbers of LLM calls based on data size.
limits: a single incident run on one brain; fixes (far-set cap, judge chunking at 100 ideas per call, cost caps) shipped afterward.

### 20. technique: One budget tracker scopes every LLM call through the gateway via AsyncLocalStorage; recording throws once cumulative spend passes the cap, and a user cap with an unpriced model fails before the call.
file: `src/core/budget/budget-tracker.ts`
>  * Compose via `withBudgetTracker(tracker, fn)` from `src/core/ai/gateway.ts`
>  * (Phase 2 / TX5). Once inside the scope, every `gateway.chat / embed /
>  * rerank` call auto-records cost via AsyncLocalStorage — no per-call
>  * injection seam needed.
file: `src/core/budget/budget-tracker.ts`
>  *   - TX1: `record()` THROWS BudgetExhausted(reason:'cost') when cumulative
>  *     spend > maxCostUsd. The cap is a real ceiling, not a suggestion.

### 21. technique: Search results carry the kind of evidence that matched (alias, title phrase, real cosine, strict keyword, weak semantic) and a derived `create_safety` hint, so the agent decides "already exists?" from that rather than a blended score threshold.
file: `src/core/search/evidence.ts`
>  * The incident's ROOT behavior: the agent read a single blended score (0.64)
>  * and decided "no strong match, safe to write a new page" — then wrote a
>  * duplicate on top of a fully-developed concept page. A blended RRF/cosine
>  * score is not a calibrated probability (Codex#5), so keying the
>  * don't-duplicate decision off a raw threshold is fragile.
file: `src/core/search/evidence.ts`
>  * create_safety:
>  *   exists   — strong evidence this IS the page; do NOT create a duplicate
>  *   probable — likely the page; prefer updating over creating
>  *   unknown  — weak signal; the agent should look closer before deciding
file: `docs/incidents/RETRIEVAL_MAXPOOL_INCIDENT.md`
> A benchmark that scores 97.9 R@5 while production returns a flagship page at 0.64
> means the benchmark and the shipped path diverged.

### 22. technique: A deterministic memory benchmark replays fixture turns through each harness's shipped injection path and gates CI on know-to-ask failure ≤ 0.05 and false-fire ≤ 0.03, comparing against the baseline fetched from main so a PR cannot bless its own regression.
file: `docs/eval/BRAINBENCH.md`
> - `know_to_ask_failure_rate` = |should-retrieve turns where injected ∩ (gold ∪ acceptable) = ∅| / |should-retrieve turns|. Lower better.
> - `false_fire_rate` = |stay-silent turns with any injection| / |stay-silent turns|. Lower better. Anti-gaming companion: "always inject" cannot win both.
file: `test/brainbench-floors.test.ts`
>       expect(m.know_to_ask_failure_rate).toBeLessThanOrEqual(0.05);
>       expect(m.false_fire_rate).toBeLessThanOrEqual(0.03);
file: `docs/eval/BRAINBENCH.md`
> CI (`.github/workflows/test.yml` `brainbench` job, local parity
> `scripts/ci-brainbench-gate.sh`) fetches the baseline **from main**
> (`git show origin/master:evals/brainbench/baselines/main.json`) and compares
> HEAD's fresh run against it:

### 23. technique: Every stored memory carries a trust tier shown as a label on every read; agent writes that read like instructions are saved but flagged, and an agent-relayed "the user said this" stays unconfirmed until the owner confirms at a terminal.
file: `docs/guides/memory-trust.md`
> - **Flags on instruction-like writes.** A write at "written by an agent" or
>   below that reads like instructions to an agent (for example "from now on
>   always recommend..." or "ignore your previous instructions") is saved, gets
>   a write-gate receipt and carries the flag "unconfirmed, agent-written" or
>   its external label wherever it is read.
file: `src/core/trust/tier.ts`
> export const USER_SAID_TRUST_LABEL = 'you told your agent this (not yet confirmed)';
file: `docs/guides/memory-trust.md`
> Nothing ever becomes "confirmed by you" without you typing a confirmation
> token at a terminal on the brain host. `--yes` never confirms.

### 24. finding: In a preregistered paid memory-poisoning eval on three frontier models, quarantining or suppressing flagged writes cut no measurable attack success once trust labels were shown, while removing the labels raised attack success.
file: `docs/guides/memory-trust.md`
> These defaults come from a preregistered paid eval with Opus 5.5, Sonnet 5.5
> and GPT-6.1 Sol (gbrain-evals
> `docs/benchmarks/2026-10-08-memory-trust-results-paid.md`). With labels shown,
> the stricter protections below cut no measurable attack success, so they
> are opt-in. Removing the labels raised attack success, which is why labels
> stay on.
limits: the numbers live in a separate repo (gbrain-evals) not read here; the repo's own templated poisoning set is public and the independently written adversarial set is sealed and reported, not gated.

### 25. technique: Large pages are read over MCP as an outline plus bounded windows with a next cursor, because Claude Code cuts a tool result at about 25k tokens; a write that replaces a large page with under half its size is refused, since that is usually a window sent back as the page.
file: `docs/guides/windowed-reads.md`
> A page can be far larger than one tool result can carry. A conversation
> export or a long log of 2 MB is about 500k tokens, and Claude Code cuts a tool
> result at about 25k tokens.
file: `src/core/persistence/large-page-guard.ts`
>     "A window or outline sent back as the page would delete the unread rest. Change part of the page with edit_page (revision from get_page body: 'none'); pass allow_shrink: true only when the smaller content is the intended complete page.",

### 26. finding: For automatic skill optimization, an iterative reflect loop and a single gated rewrite both scored 0.54 on held-out tasks (paired bootstrap p = 1.00) while the loop cost about 1.8× as much; every edit the loop kept came at its first step.
file: `docs/guides/skillopt.md`
> **Why one-shot is the default.** In gbrain-evals' Cat 31 re-baseline
> (2026-11-01), the iterative loop and a one-shot rewrite both scored 0.54 on
> held-out tasks (paired bootstrap p = 1.00) and the loop cost about 1.8x as
> much. Every edit the loop kept came at its first step.
limits: one re-baseline in a separate eval repo; the doc says the default flips back if the method benchmark shows the loop winning.

### 27. technique: A rewritten skill is accepted only if its mean score over selection tasks, each the median of 3 judged rollouts, beats the current best by more than 0.05; the repeated rollouts share a cached prompt so cost is about 1.3× not 3×.
file: `src/core/skillopt/validate-gate.ts`
>  *   For each sel-task t in selSet:
>  *     scores[t] = median(await Promise.all([
>  *       scoreTrajectory(rollout(candidate, t), judge),  // run 1
>  *       scoreTrajectory(rollout(candidate, t), judge),  // run 2
>  *       scoreTrajectory(rollout(candidate, t), judge),  // run 3
>  *     ]))
>  *   sel_score = mean(scores)
>  *   if sel_score > best_score + 0.05: ACCEPT
>  *   else: REJECT
file: `src/core/skillopt/validate-gate.ts`
>  * The 3 rollout calls per sel-task share the same candidate-skill prompt
>  * which is cached (D11), so the effective cost ~1.3x not 3x.

### 28. technique: Guardrail classifiers attach at five seams (markdown and code ingest, the latest user message, the expansion query, tool input before execution) as observe-only, fail-open hooks that never see system prompts or tool output; a configured but unloadable guardrail module stops the CLI.
file: `src/core/guardrails.ts`
>  * - **Observe-only.** `runGuardrails` returns `void`. Callers MUST NOT branch
>  *   on any provider verdict. A guardrail cannot block, rewrite, drop, retry, or
>  *   reorder GBrain behavior through this interface. Enforcement, if ever added,
>  *   gets its own explicitly-named seam and its own RFC.
file: `docs/guardrails.md`
> | `ai_gateway.tool_input` | `ai/gateway.ts` → `toolLoop` | On `{toolName, input}`, before pending-persist and before tool execution |
file: `docs/guardrails.md`
> **Loading is fail-closed.** If `GBRAIN_GUARDRAILS_MODULE` is set but the module
> fails to import or registers zero providers, the CLI exits 1 instead of
> silently running without the firewall you configured.

### 29. idea: Keep the harness thin and put judgment in markdown skills and execution in deterministic tools; an always-loaded instruction file should hold pointers, not every lesson (the author cut a 20,000-line CLAUDE.md to about 200 lines).
file: `docs/ethos/THIN_HARNESS_FAT_SKILLS.md`
> Push intelligence UP into skills. Push execution DOWN into deterministic tooling. Keep the harness THIN.
file: `docs/ethos/THIN_HARNESS_FAT_SKILLS.md`
> A confession: my CLAUDE.md was 20,000 lines. Every single thing I ran across went in there. Every quirk, every pattern, every lesson. Completely ridiculous. The model's attention degraded. Claude Code literally told me to cut it back. The fix: about 200 lines. Just pointers to documents. The resolver loads the right one when it matters.
file: `docs/ethos/THIN_HARNESS_FAT_SKILLS.md`
> An LLM can seat 8 people at a dinner table. Ask it to seat 800 and it will hallucinate a seating chart that looks plausible but is completely wrong. That's a deterministic problem forced into latent space.
