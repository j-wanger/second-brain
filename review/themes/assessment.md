# Theme assessment (2026-11-18)

Sources: seven per-theme assessments, one adversarial review of them, `review/themes/metrics.json`, FRAMEWORK.md (2, 6, 8a-8c), PROCESS.md, RUNS.md and the 25 second-brain feature records. Scores are 1-5. Where the review changed a score, dropped a gap or refuted a structure issue, this file uses the review's version.

## 1. Scorecard

| Theme | Depth | Balance | Coverage | Source strength | Structure | Usefulness | Verdict |
|---|---|---|---|---|---|---|---|
| context-engineering | 3 | 3 | 3 | 2 | 2 | 3 | The core decisions are covered, but one catch-all (keep-loaded-context-small) holds the evidence while the idea that sets the threshold has 0 findings. |
| agent-memory | 3 | 3 | 3 | 2 | 3 | 3 | Covers the whole lifecycle and records disputes honestly. The weakest-sourced theme (sample mean ~1.5, no grade 3). |
| harness-engineering | 2 | 2* | 3 | 2 | 2 | 3 | Broad and shallow: 65 ideas, median 2 findings, 19 empty. Several sub-decisions sit as techniques under catch-alls. |
| evaluation | 3 | 2 | 3 | 2 | 2 | 3 | Strong on statistics and validity. One-sided: 3 catch-alls hold 541 findings, and 44 of 62 ideas have no counter-evidence. |
| verification | 3 | 3 | 3 | 2 | 2 | 3* | The most-used theme (27 ideas cited), but 7 ideas hold 722 of 1,083 findings, and the judge-bias and checker-choice decisions have no idea of their own. |
| agent-boundaries | 2 | 3 | 3 | 2 | 3 | 3 | The core is coherent, but the headline support for signed ideas is anecdote-grade, 10 of 29 ideas are empty, and there are 0 own-run items. |
| improving-the-harness | 3 | 3 | 3 | 2 | 3 | 2 | Maps the search loop well, but almost no feature uses it, even though second-brain is itself a self-improvement loop. |

\* changed by the adversarial review: harness balance 3 to 2 (71% of its ideas have no counter-evidence, the same as evaluation); verification usefulness 4 to 3 (50% of ideas cited, 23 of 51 citations partial).

Source strength is 2 in every theme. The review re-checked 14 of the sampled grades and 13 held (the exception, pointer-left-for-enforced-rule, moves from 1 to 2).

## 2. Patterns across themes

### Strong

- **Coverage of core decisions.** Every theme covers its main builder decisions. Of the 37 gaps the assessments claimed, the review found 15 overstated and 2 wrong. In most of the overstated cases the store already holds the decision, as a technique.
- **Honest tensions.** Where counter-evidence exists, it is recorded and the theme readings say so. Examples: restraint-needs-a-missing-permission 9 against, label-first-unrecoverable-step 7:12, raw-value-summary-key 26:6, search-from-an-archive vs placebo loops.
- **Consumer link exists.** 113 ideas are cited by features across the seven themes. Verification (27 ideas, 28 met) and agent-memory (18 of 28 ideas cited, 64%) actually steer second-brain and nana-pi.

### Weak

| Pattern | Numbers | Themes |
|---|---|---|
| No own-run evidence | own-run share 0-1% of the source mix; 0-5 own-run items per theme | all 7 |
| No counter-evidence | 55-71% of ideas have none (CE 27/43, AM 16/28, HE 46/65, EV 44/62, VE 32/54, AB 18/29, IH 17/31) | all 7 |
| Catch-all ideas absorb findings | check-the-scoring-instrument 232:1, keep-loaded-context-small 209:69, deterministic-baseline-first 116:5, grade-by-world-evidence 96:0, select-changes-with-the-deployed-agent 52+ mostly off-topic | 1-4 per theme |
| Double counting | 84 findings attached both for and against the same idea (13 on keep-loaded-context-small) | store-wide |
| Single-paper dependence | gates-erode-redundant-safeguards 6 of 7 findings from one paper; the Apple ML-harness paper backs two "independent" ideas | HE, IH |
| Empty ideas | 65 ideas with 0 findings (CE 12, HE 19, EV 10, AB 10, VE 6, AM 4, IH 4) | all 7 |
| Weak typical evidence | sampled means 1.5-1.9 of 3; usually single runs, the authors' own systems, one model, no variance | all 7 |
| Verifier bad rate | 15.3% (EV) to 21.9% (HE), same-model verifier | all 7 |
| Signed ideas on thin ground | small-shards-localize-failures 0 findings; write-provenance-gate 0 for; knowledge-moves-between-layers 2; tests-own-their-data 2 anecdotes; score-decisions-as-made 1 | CE, AM, VE, EV |

The weaknesses lie in the evidence and the structure, not in the prose. Depth and balance numbers are inflated in both directions. Catch-alls make depth look higher than it is. Technique-level sub-decisions and new, empty ideas make coverage look lower than it is.

## 3. Per theme

### context-engineering
- **Context-length findings are on the wrong idea.** long-context-degrades, length-alone-hurt-open-models and closed-models-small-length-penalty sit on keep-loaded-context-small, and shuffled-haystack-beat-ordered sits on reading-is-a-stage. measure-effective-context-length has 0 findings. Cause (review): that idea was created in b155, after those findings were extracted, and nothing backfills. Effect: the INDEX.md cap (index-and-find, partial) has no threshold to cite.
- **Confirmed gaps:** representing a codebase up front (aider repo map `~/na-na-research/notes/items/aider-chat-2024-09-26-architect-html.md`, `arxiv-org-abs-2601-20404.md`) and observation format for GUI or browser agents (`gh-microsoft-playwright-mcp.md`, `gh-chromedevtools-chrome-devtools-mcp.md`). Goal re-anchoring exists only as techniques (compaction-reinjects-user-messages, recite-the-plan-at-the-end): promote, do not ingest. Per-model adaptation is covered by select-changes-with-the-deployed-agent (gap dropped).
- **Structure:** four ideas cover ask, act or abstain without saying which governs (ask-before-acting 32/5, finish-unblocked-work 0/0, serve-a-working-default 0/0, abstain 7/1). tool-interface-is-context leans on tool-set evidence, which belongs to harness-engineering.

### agent-memory
- **Evidence is the weakest of the seven.** All 14 sampled findings are grade 1-2. Signed ideas rest on results inside their own run-to-run spread: consolidation-lost-solved-tasks (0.474-0.789 across recompressions), write-curation-resisted-flood (single seed), agents-on-raw-history-beat-memory-stores (photo-caption confound).
- **Confirmed gap:** whether memory pays for itself against no memory. Findings exist (distilled-lessons-below-no-memory, online-memory-trails-early, Memory Tax `arxiv-org-abs-2610-34073`), but no rule. Forgetting, deletion and dedup are technique-level (decayed-retention-with-reinforcement, dedup-ladder-model-last, propagate-invalidation's statement). New only at idea level: delete versus downweight, and verifiable deletion reaching embeddings and summaries (the PII angle, `arxiv-org-abs-2606-30306.md`).
- **Structure:** the raw/derived and gate-writes merges proposed by the assessment are already done through parent links (refuted). What remains: selective-repair carries about 20 code and test-cleanup findings (re-home the findings, keep the idea), and memory-index-retrieve-read and memory-timing-schedule (23:0) are taxonomies that cannot be contradicted.

### harness-engineering
- **Six of seven claimed gaps are techniques under catch-alls:** provider-failover-breaker and request-id-idempotent-retry (retry-only-on-the-cause), resume-reruns-only-unfinished-steps (spend-before-the-run), parallel-batch-meta-tool, timeout-as-normal-result, lazy-sandbox latency. Confirmed gap: choosing the step or turn cap, and what a capped run must leave behind (`gh-anthropics-claude-agent-sdk-python.md`, `code-claude-com-docs-en-goal.md`).
- **Headline evidence is weak.** blind-retries-of-stalled-agent (one issue report), fresh-session-per-task-beat-one-session (74% vs 4%, one run per condition), tool-menu-hurt-weak-model (one run, mock tools). The decisions the consumers face (lane cap, typed reviewer verdict, cold restart vs keep) rest on off-domain or contested evidence.
- **Structure:** the liveness (4 ideas, 2 findings), message-delivery (2 ideas, 0 findings) and retry/isolate clusters restate each other. About 10 ideas are technique-level. Of the claimed unit-size trio, only generation-unit-size-matters and one-unit-per-fresh-session overlap (freeze-accepted-stages is distinct).

### evaluation
- **Catch-alls and one-sided support.** check-the-scoring-instrument 232:1, cost-beside-accuracy 173:3 (its "against" findings are about adaptive item selection, a separate decision), small-gaps-need-intervals 144:1.
- **The store fails its own evaluation rules.** Both feature gaps sit on the store's quality claim: holdout-matches-the-claim (planted tests never re-run on the current pipeline) and compare-like-windows (process changes never compared before and after). The signed holdout idea is backed by a grade-1 finding (one real duplicate pair).
- **Confirmed gaps:** benchmark lifecycle (saturation, retirement; `arxiv-org-abs-2602-16763.md`, `gh-allenai-fluid-benchmarking.md`) and the protocol for human labelling (`fangz-cs__ClarifyCodeBench.md`). Judge validation is dropped as a duplicate of verification's judge-bias gap. Power sizing (power-before-running), user simulators and online A/B exist below idea level.

### verification
- **Confirmed gaps, evidence already filed under independent-verifier:** controlling judge bias (judges-favor-own-output, judge-both-orders; `arxiv-org-abs-2404-13076.md`, `ArjunPanickssery__self_recognition.md`) and choosing the kind of checker (five-property-patterns, generator-plus-checker; PBT-Bench `arxiv-org-abs-2605-15229.md`). Also confirmed: visual or interactive output, and how often to remeasure a checker. second-brain measured its verifier once (7 of 10).
- **Signed ideas without support:** small-shards-localize-failures (0), tests-own-their-data (2 anecdotes), review-checks-correctness-not-need (self-report). grade-by-world-evidence is 96:0. The strongest sampled finding (pre-registered, 1,920 runs per level) counts against signed enforce-advice-at-action-points.
- **Cross-theme conflict:** verification proposes moving enforce-advice-at-action-points out, but guard-the-boundary-out-of-reach (agent-boundaries) is its child. Decide both moves together.

### agent-boundaries
- **Headline support is anecdote.** approval-prompts-mostly-approved (vendor 93%, no method), agent-bypassed-hook-despite-bans (one issue, bypass inferred), agents-switched-off-the-merge-gate (one company), ci-router-bugs (four bugs). The better-designed findings (admin-folder-prohibition, format bans) cut against restraint-needs-a-missing-permission.
- **Confirmed gaps:** choosing isolation tier (`docker-com-blog-why-microvms...md`, `gh-trailofbits-coop.md`, `google__gvisor.md`), runtime monitor with kill switch and credential revocation (`eunomia-bpf__agentsight.md`, `gh-tiann-hapi.md`), policy expressivity (`gh-nvidia-openshell.md`), and exfiltration side channels (dns-channel-open-under-proxy-block is attached to fixed-boundary, not lethal-trifecta). Agent-as-adversary is covered by existing defences (gap dropped).
- **Structure:** the "four restate one rule" merge is refuted; they make distinct decisions. Kept: lethal-trifecta / untrusted-input / authorize-as-a-set restate one flow-control defence, and the monotonic-authority ideas (delegation, agent-drafts) have 0 findings.

### improving-the-harness
- **Little use where it should be used.** Features cite 2 ideas (1 met, 1 gap). second-brain runs ingest, verify, fix and process-change rounds, which is a self-improvement loop, yet it applies almost none of regularize-search-moves, paired gates or rescore-earlier-tasks.
- **Catch-all:** select-changes-with-the-deployed-agent holds about 52 findings, most showing only that effects differ by model, and is unsigned. gates-erode-redundant-safeguards: 6 of 7 findings from one paper, and only 7 of its 14 preregistered predictions held.
- **Confirmed gaps:** staged rollout and rollback of a harness change (MetaMateCR `arxiv-org-abs-2507-13499.md`), building training environments (`gh-r2e-gym-r2e-gym.md`, `gh-gair-nlp-openswe.md`), SFT vs RL (`arxiv-org-abs-2601-20789.md`), and turning production signals into change candidates.

## 4. What to work on next

Ranked by value per cost, weighted toward the consumer features marked partial or gap. Value is what changes; cost is low, medium or high.

| # | Work | Value | Cost | First step |
|---|---|---|---|---|
| 1 | **Four lints in `./sb lint`:** (a) a finding attached both + and - to one idea; (b) two findings on one idea from the same source; (c) a merge or move proposal against an idea that already has the proposed parent; (d) a new idea created with 0 findings while `./sb find` returns findings matching it (backfill). | Makes every count in this assessment honest. Prevents the measure-effective-context-length problem from recurring. Stops consolidation from redoing parent links. Applies to all 7 themes. | low | Write lint (a) and list the 84 cases; resolve keep-loaded-context-small's 13 first. |
| 2 | **Re-home the context-length findings** to measure-effective-context-length (the three above, shuffled-haystack, context-rot-no-stable-onset), and attach the chroma context-rot and `arxiv-org-abs-2510-05381` notes. | Gives the INDEX.md cap (index-and-find, partial) a basis. Removes the empty threshold idea. | low | `./sb find "context length degrade"`; move the attachments, logged as `move`. |
| 3 | **Re-measure our own verifier** on the current pipeline (two-stage extraction, lanes, dual verifiers, merge repair) with a planted panel sized by power-before-running. Add Wilson intervals and per-batch cost to `./sb measure`. Repeat every N batches. Record each as a `sources/runs/` record. | Closes or moves batch-verifier, planted-tests, measure and holdout-matches-the-claim (an evaluation gap). Tells whether the 15-22% bad rates are real. First own-run findings on independent-verifier and measure-checker-on-a-panel. | medium | Write the preregistered run record (question, plants, prediction, threshold) before building the panel. |
| 4 | **Own-run INDEX.md size test:** resolvers on the current INDEX.md (13,181 words) vs a capped or retrieved index. Score verifier bad rate, retrieval misses (never in candidates_checked) and tokens. | First own-run evidence for signed keep-loaded-context-small. Decides the index-and-find partial. Also tests hybrid-retrieval against BM25 if a second arm is added. | medium | Preregister in `sources/runs/`; pick 2 comparable batches (compare-like-windows). |
| 5 | **Consolidation pass 2, aimed at catch-alls.** Split check-the-scoring-instrument, small-gaps-need-intervals, keep-loaded-context-small, independent-verifier, deterministic-baseline-first and select-changes-with-the-deployed-agent. Promote technique-level decisions to ideas where they pass admission: failover, idempotent retry, resume, power, goal re-anchoring, dedup, forgetting, judge bias, checker kind. Run cross-theme, after lint (c). | Raises coverage without new ingest (about 9 of the 15 overstated gaps). Makes catch-alls decidable. Demotes about 25 technique-level ideas (HE about 10, VE 6, EV 5, IH 6). | medium | Generate a list of ideas over 3x their theme's median findings, each with its techniques; feed it to CONSOLIDATE. |
| 6 | **Counter-evidence pass on signed ideas with 0 against:** grade-by-world-evidence 96:0, check-a-setting-by-its-effect 40:0, judge-part-changes-by-whole-run 40:0, memory-timing-schedule 23:0, untrusted-input-cannot-choose-actions 15:0, note-is-a-bet 11:0, single-writer-agents 9:0, lethal-trifecta (attach dns-channel-open-under-proxy-block), benchmark-contamination (attach pretraining-familiarity-need-not-help). | Turns "always" into "when". The extraction already done contains many of these limits (in Sources lines, in notes). | low | Re-read the limits lines of each idea's attached sources; attach as `evidence-`. |
| 7 | **Thin signed ideas: back up or send to the owner.** small-shards-localize-failures (0), write-provenance-gate (0 for), knowledge-moves-between-layers (2), tests-own-their-data (2 anecdotes), review-checks-correctness-not-need (self-report), score-decisions-as-made (1), gates-erode-redundant-safeguards (one paper). | Stops grade-1 evidence from carrying signed status. nana-pi's plan-review gap depends on review-checks-correctness-not-need. | low | One Atlas card per idea listing its evidence and grades; the owner keeps, rewords or unsigns. |
| 8 | **Per-finding strength grade (1-3)** in evidence frontmatter, set at extraction, with strength-weighted support per idea in metrics.json. | Raw counts stop standing in for support. Lets the work list target weak support automatically. | low | Add the field to EXTRACT.md and lint; backfill only the findings on signed ideas first. |
| 9 | **Targeted ingest for confirmed gaps with a consumer need:** verification judge bias and checker kind; boundaries isolation tier and runtime monitor/kill switch (nana-pi's unshipped containment, "nothing checks after a denial"); memory ROI; harness step cap; improving-the-harness rollout and rollback. Corpus candidates are listed in section 3. | Closes the gaps that consumer partials point at. Most sources are already in `~/na-na-research`. | medium | Preregister one batch with these notes only; require two independent sources before any new idea. |
| 10 | **Resolve the ask/act/abstain cluster** into one tradeoff with conditions, and put unclear verdicts to the owner. | Fixes fix-lane's ask-before-acting partial (unclear_for_owner never surfaced) and nana-pi's ask rule. | low | Consolidate proposal for the four ideas; add an Atlas queue for `unclear_for_owner`. |

Not on the list: mining nana-pi lane and gate logs (lane cap, cold restart, reviewer verdict parse, denials). It is high value for nana-pi, but those logs are another project's evidence, so it belongs in nana-pi's work list. Under RUNS.md they would count as a separate source, not as own-run.

## 5. What this says about the process

### What the assessments show

| Pipeline stage | Weakness it causes | Evidence |
|---|---|---|
| Source selection | Sources come from the reading queue (notes written for na-na projects), not from consumer needs. 51-72% are repo-inferred. Confirmed gaps already have candidate notes in the corpus, so the corpus is not what is short. | Source mix in metrics.json; corpus_candidates in every confirmed gap. |
| Extraction | Findings attach to the nearest large idea, so catch-alls grow (keep-small 209, check-the-scoring-instrument 232). New sub-decisions get filed as techniques under them (9 of 15 overstated gaps). Extraction collects support, rarely limits (55-71% of ideas without counter-evidence). The same finding is attached both ways 84 times. | Review cross-theme points 1 and 4. |
| Resolver | A new idea is created empty and never backfilled (measure-effective-context-length, b155). Admission part 3 (two independent sources) is advisory, so ideas resting on one paper or one author pass. | Review point 5; consolidation feature: lesson-reach-needs-independent-cases partial. |
| Verification | The verifier judges whether a decision matches its source, not whether the source is strong or independent. Same brief and same model for both runs (union-of-checkers-catches-more partial). Measured once (7/10). Bad rates of 15-22% per theme with no interval. Theme verify and recheck rounds fixed wording only. | dual-verifier-merge, batch-verifier and planted-tests features; verification assessment. |
| Consolidation | Pass 1 worked from flat idea lists in some places. The assessments repeated that mistake: 3 of the proposed restructures already exist as parent links. Per-theme consolidation conflicts across themes (enforce-advice vs guard-the-boundary). | Review point 2-3. |
| Own runs | RUNS.md exists but has produced 0-5 items per theme. second-brain is a memory store, a verifier pipeline and a self-improvement loop, and could test agent-memory, verification, evaluation and improving-the-harness ideas on itself. | metrics.json own_run_items; feature partials. |

### What I infer (not shown directly)

- The magnet effect is probably driven by retrieval. `./sb find` is BM25, and 8,190 evidence items crowd ideas out of its top 8 (index-and-find). A resolver sees the big, well-linked idea first and attaches there. Testing this is cheap: log candidate rank against the chosen idea.
- One-sided support is probably a prompt effect. Extractors are asked what a source supports. A source's limits section becomes a Sources-line caveat, not an `evidence-`.
- Same-model verifiers likely share blind spots with the resolver on attachment choice, so the bad rate understates misattachment. Item 3 above would show it.
- The store grows ideas from what it reads, not from decisions the consumers face. improving-the-harness is the clearest case: well mapped, almost unused.

### Process changes

1. **Lints from item 1**, plus a catch-all alarm: any idea over 3x its theme's median findings, or with over 50% of a theme's findings, goes on the next consolidation list.
2. **Backfill on creation:** creating an idea runs `./sb find` on its statement and proposes attaching matching findings in the same batch.
3. **Promotion rule:** a technique that names its own design decision and has 2 or more independent sources is proposed as an idea at the next consolidation.
4. **Counter-evidence as a required field:** extraction records the source's stated limits as candidate `evidence-` items, not only as caveats.
5. **Strength grade and independence at extraction** (items 8 and 1b). Admission part 3 checked by code.
6. **Own-run lane:** each round closes at least one preregistered run record tied to a partial second-brain feature.
7. **Consumer-driven selection:** the ingest queue is built from (a) confirmed gaps with a consumer partial or gap, (b) signed ideas with fewer than two independent sources, (c) signed ideas with 0 against after 10 or more findings. The reading queue fills only what remains.

### How per-theme assessment should drive the process

Measure each round, per theme, from code (extend metrics.json):
- findings median, zero-finding ideas, and the share held by the top idea;
- share of ideas without counter-evidence, and the share of signed ideas without it;
- double attachments and same-source duplicates;
- strength-weighted support per signed idea;
- own-run items;
- feature counts (met, partial, gap) per theme;
- verifier bad rate with a Wilson interval and the last remeasure date.

Triggers:
- **Targeted ingest:** a confirmed gap tied to a consumer partial or gap; a signed idea under two independent sources; a signed idea with 0 against after 10 findings.
- **Consolidation:** catch-all alarm; zero-finding ideas older than 3 batches; any theme where more than 15% of ideas are technique-level.
- **Own run:** a feature partial whose fix depends on a number the store lacks (the INDEX.md cap, verifier catch rate, BM25 vs fusion).
- **Full reassessment:** after each consolidation pass, or every 20 batches. Compare against this file on like windows. Always follow it with an adversarial review that checks parent links and technique lines; this round it overturned 17 of 37 gaps and 6 structure claims.

## 6. Limits of this assessment

- **One model family.** The store, its verifiers, the seven assessments and the adversarial review all come from the same model family. Shared blind spots are likely, and kappa 0.96 between same-model classifiers says little about correctness.
- **Sampled evidence.** 12-16 findings per theme (about 97 in total), mostly on signed ideas, graded by a model. The grades held in 13 of 14 review checks, but that is the same model checking itself.
- **Gaps reflect a model's view of the field.** "Missing decision" means missing relative to what the assessor thinks builders decide. The review overturned 17 of 37 claimed gaps (my count from its verdicts: 20 hold, 15 overstated, 2 wrong; its own summary says 19/15/3). The remaining 20 have not been checked by a second pass at technique level.
- **Metrics drift.** Counts moved while this was written (keep-small 202 to 209 for, check-the-scoring-instrument 224 to 232). Numbers are as of 2026-11-18.
- **Usefulness depends on feature records.** Those records were written by the same orchestrator and partly stale (govcheck: label-independent-of-compared-systems partial). na-na is paused, so improving-the-harness usefulness is understated for that project.
- **Scores are coarse.** 1-5 per dimension, with no interval. A one-point difference between themes is not meaningful.
