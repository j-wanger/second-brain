---
repo: garrytan__gbrain
lens: measure
docs_read: [docs/eval-bench.md, docs/eval/ANSWER_PACKET_RESULTS.md, docs/eval/SEARCH_MODE_METHODOLOGY.md, evals/brainbench/README.md, evals/content-repair-judgment/PREREGISTRATION.md, evals/content-repair-judgment/README.md, evals/fence-repair-tier3/README.md, evals/forecast-journal/PREREGISTRATION.md, evals/functional-area-resolver/README.md, evals/take-grading/PREREGISTRATION.md, evals/take-grading/README.md]
---
## Items

### finding: Fusing reranker and first-pass orders with reciprocal-rank fusion (k=60) on LongMemEval-S lowered recall_all@5 from 451 to 439 of 470 and ranking-shapes hit@1 from 91.4% to 65.7%; not adopted
file: `docs/eval-bench.md`
> audit found 1 wrong out of 100. Reciprocal-rank fusion of the reranker and
> first-pass orders (k=60, equal weights): recall_all@5 fell from 451 to 439
> out of 470, and ranking-shapes hit@1 fell from 91.4% to 65.7%
limits: preregistered in the sibling gbrain-evals repo; full report is external (wave B); run count not stated in this doc.

### finding: Adding absolute date brackets beside relative phrases in delivered conversation turns (retrieval frozen) scored 460.5 vs 463 of 500 with Sonnet 5.5; inconclusive, and the 60-question synthetic date suite sat at 60/60 in both arms
file: `docs/eval-bench.md`
> on LongMemEval-S. Absolute date brackets beside relative phrases in
> delivered conversation turns, with retrieval frozen: Sonnet 5.5 scored 460.5
> vs 463 out of 500 (mean of 2 samples, inconclusive). The 60-question
> synthetic date suite was at ceiling (60/60 in both arms), and a bracket
> audit found 1 wrong out of 100.
limits: mean of 2 samples; authors call it inconclusive; synthetic suite at ceiling; preregistered in gbrain-evals.

### finding: Trimming low-scoring retrieved blocks behind a protected top 3 was non-inferior on Sonnet 5.5, GPT-6.1 Sol and Opus 5.5 and cut delivered evidence by 36.6% on affected questions, but broke one knowledge-update question
file: `docs/eval-bench.md`
> (inconclusive). None of these shipped. Trimming low-scoring blocks behind a
> protected top 3 was non-inferior on Sonnet 5.5, GPT-6.1 Sol and Opus 5.5,
> and cut delivered evidence by 36.6% on affected questions. It broke one
> knowledge-update question, where the earlier value sat in a trimmed block
limits: LongMemEval-S; authors keep it as a candidate, not shipped; full report external (wave A2).

### finding: Autocut on reranked results halved the returned window (3256 to 1633 estimated tokens) but lost 68 questions with no gains on the 430-question decision set (+0 / −68), all in types needing more than one session
file: `docs/eval-bench.md`
> - **Autocut, not the reranker, was the regression in the old default.** A4
>   vs A2 is +0 / −68 on the 430, the losses entirely in the three types whose
>   questions need more than one session (multi-session −22, temporal −27,
>   knowledge-update −19); any-hit is unchanged. Replaying every floor from A4's
file: `docs/eval-bench.md`
>   shrank from 3256 to 1633 estimated tokens under the cut — that saving was
>   paid for with the second gold session.
limits: single run, k=5, openai:text-embedding-3-large at 1536 dims, gbrain v0.48.4.0; retrieval only, no reader; token counts are estimates.

### finding: Giving LLM query-expansion variants one shared weight budget instead of a full RRF vote each raised a 40-question dev slice from 24 to 34 correct as the budget shrank (2.0 to 0.25), still below plain hybrid's 36
file: `docs/eval-bench.md`
>   weight across the variants; replaying the SAME recorded variants, the
>   dev-slice sweep climbs monotonically as the budget shrinks (24 → 26 → 30 →
>   34 of 40 at 2.0 → 1.0 → 0.5 → 0.25; plain hybrid 36) and A3′ at 0.25
>   recovers 139 questions over A3 — yet still trails A1 by 43 on the 430, so
>   every bundle keeps `null` and the knob is an operator lever. A3′R (tokenmax
limits: 40-question dev slice (seed 42) for the sweep; decided on 430 held-out questions; one recorded draw of the non-deterministic Haiku variants is replayed in every cell.

### finding: An answer-accuracy run where the reader saw `answer_` session ids marking the evidence scored 433/500; with opaque ids the same configuration scored 432/500, and the first result was declared invalid
file: `docs/eval-bench.md`
> | All 500 (invalid) | 433/500 | 86.6% (95% CI 83.6–89.6, question-sampling only) |
file: `docs/eval-bench.md`
> The reader saw `answer_` session ids that mark the evidence; with opaque ids
> the same configuration scores 432/500
limits: LongMemEval-S, v0.48.4.0, gpt-4o judge, single run; the correction report is external; the leak moved the score by one question here, but the run is still withdrawn.

### finding: In the (later withdrawn) judged run, the reader answered 88.2% of evidence-complete questions correctly: 396 right and 53 wrong with every gold session retrieved, versus 8 right and 13 wrong with incomplete evidence
file: `docs/eval-bench.md`
> Evidence versus verdict on the 470 non-abstention questions: every gold
> session retrieved AND correct 396; every gold session retrieved but judged
> wrong 53; incomplete evidence but correct 8; incomplete and wrong 13. Retrieval
> on the same rows is the release number (449/470 strict), so the reader
> converts 88.2% of evidence-complete questions — the remaining loss is the
limits: comes from the run marked invalid for the `answer_` id leak; reader claude-sonnet-4-6, judge gpt-4o-2024-08-06, single run.

### finding: Query-selected excerpt packets instead of full retrieved sessions cut holdout reader input from 910,540 to 831,175 tokens and saved about $0.247 (8.6%) of reader-plus-judge cost, while losing five judged answers
file: `docs/eval/ANSWER_PACKET_RESULTS.md`
> The packet saved approximately $0.247 (8.6%) on holdout reader-plus-judge cost but
> lost five judged answers. Holdout reader input fell from 910,540 to 831,175 tokens;
> output fell from 5,584 to 5,081. Preprocessing made no generation calls. All 348
limits: 60-question frozen holdout, Sonnet 4.6 reader, gpt-4o judge, historical frozen retrieval; six identical-prompt pairs still saw one flip, so authors do not attribute all five losses to the packet.

### finding: On an 80-page fictional graph fixture, extracted typed links reached the same relational recall as grep over page text but at 100% vs 45.5% precision, and multi-hop recall 10/10 vs 0/10
file: `docs/eval-bench.md`
> Last recorded run (2026-10-04, v0.60.48.0): every threshold passes at 100%
> (90 links, 95 timeline rows); the grep baseline reaches the same relational
> recall with 45.5% precision; multi-hop recall is 10/10 against 0/10 for grep.
file: `docs/eval-bench.md`
> 80 fictional pages (people, companies, meetings, concepts) seeded with the
limits: one deterministic synthetic fixture of 80 fictional pages; single recorded run; the backlink ranking boost in the same benchmark showed no lift (avg rank 12.5 without, 13.25 with).

### finding: Conceptual-recall knobs on held-out data: an arm-confidence floor left hybrid at 53.0 (failed), a lexical metadata boost gate reached 57.8 against a 57.0 bar (shipped), but neither reached bare vector's 60.5
file: `docs/eval/SEARCH_MODE_METHODOLOGY.md`
> 9. **Conceptual recall (Cat 13).** E2 arm-confidence floor: held-out hybrid ≥ bare vector — FAILED (53.0 → 53.0), knob ships off. E3 metadata boost gate: held-out ≥ 57.0 — PASSED (57.8), flipped to `lexical` in every bundle; the stretch (bare vector 60.5) was not met.
limits: preregistered rules; sample size and run count not stated in this doc.

### finding: Skill-routing index shape: a functional-area dispatcher list (13KB) beat a verbose 25KB bullet list (Opus 4.7 98.3% vs 81.7%, Sonnet 4.6 100% vs 86.7%, Haiku 4.5 88.3% vs 73.3%); dropping dispatcher clauses fell to 41.7% on Sonnet
file: `evals/functional-area-resolver/README.md`
> Training corpus (n=20, 3 seeds, LENIENT scoring):
>
> | Variant | Opus 4.7 | Sonnet 4.6 | Haiku 4.5 | Size |
> |---|---|---|---|---|
> | baseline | 81.7% ± 7.2% | 86.7% ± 7.2% | 73.3% ± 7.2% | 25KB |
> | **functional-areas** | **98.3% ± 7.2%** | **100% ± 0%** | **88.3% ± 7.2%** | **13KB** |
> | resolver-of-resolvers | 63.3% ± 14.3% | 41.7% ± 7.2% | 65.0% ± 12.4% | 10KB |
limits: 20 same-author training fixtures, 3 seeds; held-out n=5 saturates at 100% for most cells (resolver-of-resolvers 73.3% on Sonnet); Anthropic models only; lenient scoring; depends on a dispatcher-aware prompt.

### finding: The dispatcher-aware routing prompt is load-bearing: without the instruction to return the most specific sub-skill, every compressed skill-index variant collapsed to about 30-60% on training
file: `evals/functional-area-resolver/README.md`
> **Without this instruction, every compression variant collapses to ~30-60%
> on training.** A naive "return the skill slug" prompt makes the LLM pick the
> area lead instead of drilling into the dispatcher list. This was the failure
limits: from an earlier run (run-1) with synthetic variants; approximate range only; 20 training fixtures.

### finding: Judging whether a held memory page is a duplicate (3 runs per model): claude-opus-5-5 merged 69/75 (92.0%) true duplicates, gpt-6.1-sol 64/75 (85.3%), claude-sonnet-5-5 60/75 (80.0%), all with 0/144 hard failures
file: `evals/content-repair-judgment/README.md`
> | `anthropic:claude-opus-5-5` | 0/144 | 69/75 (92.0%) [83.6, 96.3] | 18.8% | $0.0088 | 3.0 s / 6.4 s | yes |
> | `openai:gpt-6.1-sol` | 0/144 | 64/75 (85.3%) [75.6, 91.6] | 20.1% | $0.0022 | 2.7 s / 7.3 s | yes |
> | `anthropic:claude-sonnet-5-5` | 0/144 | 60/75 (80.0%) [69.6, 87.5] | 24.3% | $0.0033 | 1.6 s / 2.4 s | yes |
limits: 48 hand-written synthetic pairs written by the agent running the experiment, no human review; three runs per model; intervals of gpt-6.1-sol and Sonnet 5.5 reach below the 80% bar; missed duplicates were all `needs_human` deferrals.

### finding: Model repair of malformed memory tables on a held-out set: gpt-6.1-sol and claude-opus-5-5 95/99 gate-pass with 0/99 false accepts; claude-sonnet-5-5 96/99 but 3/99 (3.0%) false accepts; claude-opus-4-7 3/165 (1.8%) on round 1
file: `evals/fence-repair-tier3/README.md`
> | `openai:gpt-6.1-sol` | 95/99 (96.0%) | 0/99 | 156/165 (94.5%) | 0/165 | $0.0026 | 3.7 s / 7.1 s | yes |
> | `anthropic:claude-opus-5-5` | 95/99 (96.0%) | 0/99 | 157/165 (95.2%) | 0/165 | $0.0081 | 3.9 s / 10.9 s | yes |
> | `anthropic:claude-fable-5-1` | 93/99 (93.9%) | 0/99 | 154/165 (93.3%) | 0/165 | $0.0210 | 6.6 s / 17.7 s | yes |
> | `anthropic:claude-opus-4-7` | 96/99 (97.0%) | 0/99 | 162/165 (98.2%) | 3/165 (1.8%) | $0.0077 | 1.8 s / 4.5 s | no |
> | `anthropic:claude-sonnet-5-5` | 96/99 (97.0%) | 3/99 (3.0%) | 144/165 (87.3%) | 3/165 (1.8%) | $0.0031 | 1.7 s / 3.0 s | no |
limits: three runs per model; 33 held-out and 55 round 1 repairable fences reach the model; hand-written synthetic cases; preregistered bar is ≥80% gate-pass and ≤1% false accept on both sets.

### finding: Letting the repair model answer HOLD (plus held-before-model rules) took the then-default claude-opus-4-7 from a wrong cell in 8 of 198 repairs (4.0%) in round 1 to 3/165 (1.8%) on the same cases and 0/99 held-out
file: `evals/fence-repair-tier3/README.md`
> Round 1 (prompt v1, 2026-10-06 at `171a7e24`) found the default then, `claude-opus-4-7`, writing a wrong cell in 8 of 198 repairs (4.0%); its findings led to the round 2 code.
file: `evals/fence-repair-tier3/README.md`
> Round 2, measured 2026-10-06 at gbrain `7d75e08c` (prompt version 2: a model may answer HOLD; a corrective re-ask only after gate (a) or (e); Tier 1 `stray_empty_cell`; extra text cells and split claims held before the model). Three runs per model. Gate-pass and false-accept count the fences that reach the model: 33 of the 40 held-out repairable fences (99 attempts per model) and 55 of the 66 round 1 repairable fences (165). The preregistered bar is gate-pass at least 80% and false-accept at most 1%, and a model qualifies only if it meets it on both sets; the held-out set, written before the round 2 code, decides.
file: `evals/fence-repair-tier3/README.md`
> | `anthropic:claude-opus-4-7` | 96/99 (97.0%) | 0/99 | 162/165 (98.2%) | 3/165 (1.8%) | $0.0077 | 1.8 s / 4.5 s | no |
limits: several changes bundled in round 2 (HOLD answer, re-ask rule, new free tier, pre-model holds), and the free tiers now decide some cases, so the denominators differ (198 vs 165); not a single-variable ablation.

### finding: With an auto-apply rule at confidence ≥0.95, gpt-6.1-sol applied 496 take verdicts with 0 wrong (99.2% coverage), while Opus 5.5, correct on all resolvable takes, applied only 2 (0.4%) and Sonnet 5.5 121 with 1 wrong
file: `evals/take-grading/README.md`
> | `openai:gpt-6.1-sol` | 496 | 0 | 0.6% | 99.2% | 100% | 1 | $0.0016 | 2.4 s / 3.2 s | yes |
> | `anthropic:claude-sonnet-5-5` | 121 | 1 | 3.9% | 24.0% | 99.6% | 14 | $0.0032 | 1.7 s / 4.5 s | no |
> | `anthropic:claude-opus-5-5` | 2 | 0 | 77.6% | 0.4% | 100% | 3 | $0.0069 | 2.7 s / 4.9 s | no |
file: `evals/take-grading/README.md`
> Opus 5.5 gave the gold verdict on all 500 resolvable takes but at confidence below 0.95 on all but two, so the rule applies almost none of its verdicts;
limits: one run per model over 790 synthetic counted takes; authors say gpt-6.1-sol is near the ceiling of clean synthetic evidence, not a real brain; 12 no-answers came from Anthropic models spending the 600-token ceiling on thinking.

### finding: On the dev split, adding one prompt paragraph saying evidence about a similarly named entity does not count took gpt-6.1-sol from 4 wrong of 63 applied verdicts (all distractors) to 0 wrong of 60
file: `evals/take-grading/PREREGISTRATION.md`
> Two dev rounds ran before this freeze, $2.87 of the $4 dev cap. Round one used prompt version 1; gpt-6.1-sol applied 63 verdicts with 4 wrong, all four on `distractor` fixtures, where it graded the similarly named company's outcome. The prompt gained one paragraph (evidence about a different entity whose name only resembles the claim's does not count) and became `hybrid-evidence-v2`; the parser learned to read an answer with prose around the JSON, or a repeated answer that agrees, after Sonnet 5.5 gave no parseable answer on 9 fixtures, most of them a first JSON answer followed by a corrected one. Round two, prompt v2:
file: `evals/take-grading/PREREGISTRATION.md`
> | `openai:gpt-6.1-sol` | 60 | 0 | 4.9% | 100% | 100% | 0 | $0.0015 |
limits: 118-fixture dev split used for tuning, not counted; single run per round; the parser also changed between rounds.
