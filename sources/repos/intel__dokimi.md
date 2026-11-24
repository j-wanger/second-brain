---
repo: intel__dokimi
url: https://github.com/intel/dokimi
commit: fbd9206d2830b0931bc932297feb61306cb816ee
studied: 2026-11-16
files_read: [README.md, VISION.md, AGENTS.md, dokimi/docs/skill-novelty-evidence.md, dokimi/docs/context-window.md, dokimi/docs/tool-preference.md, dokimi/docs/preparing-a-repository-evidence.md, dokimi/dokimi/context/trace.py, dokimi/dokimi/novelty/measure.py, dokimi/dokimi/novelty/probes.py, dokimi/dokimi/novelty/retention.py, dokimi/dokimi/eval/redteam.py, dokimi/research/records/finding/F001.md, dokimi/research/records/finding/F005.md, dokimi/research/records/finding/F011.md, dokimi/research/records/finding/F013.md, dokimi/research/records/finding/F015.md, dokimi/research/records/finding/F016.md, dokimi/research/records/finding/F017.md, dokimi/research/records/experiment/X013.md, dokimi/research/records/experiment/X014.md, dokimi/research/records/experiment/X016.md, dokimi/research/records/experiment/X017.md, dokimi/research/records/experiment/X021.md, dokimi/research/records/experiment/X022.md, dokimi/research/records/experiment/X023.md]
---
An A/B evaluation framework for agent context (skills, AGENTS.md, docs, MCP servers): it runs the same questions or coding tasks with and without one change, grades both the same way and reports paired differences per model, plus a "novelty" analysis of which claims in a skill the model already knew. Its docs and research register hold many measured results on how context changes agent behaviour.

## Items

### 1. finding: Most of a skill's content is already known to a frontier model under lenient grading (0.700 for claude-opus-5, n=573), but under strict grading 0.382 is still missing with the skill loaded; exact values and qualifiers are what skills supply
file: `dokimi/docs/skill-novelty-evidence.md`
> | claude-opus-5 | 573 | 0.209 | **0.700** | 0.019 | 0.072 |
file: `dokimi/docs/skill-novelty-evidence.md`
> | claude-opus-5 | 573 | 0.363 | 0.216 | 0.038 | 0.382 |
file: `dokimi/docs/skill-novelty-evidence.md`
> (0.363) on `claude-opus-5` is exactly the class *"the model knew the shape, the skill supplied the
> precision"*. **Qualifiers and exact values are what these skills are for.**
limits: one corpus (33 skills of intel/skills at one commit); run with a prototype outside the repo, "treat the tables below as evidence for the design, not as a regression baseline"; LLM judge with 6-way agreement 0.664 and binary 0.852; human gold review not yet filled in.

### 2. finding: Same-length off-topic text (placebo arm) dropped grok-4.6 from 0.352 to 0.104 and claude-haiku-4-5 from 0.340 to 0.130; strong models ignored it, so a context gain must beat a length-matched placebo, not just nothing
file: `dokimi/docs/skill-novelty-evidence.md`
> - **`placebo`** is domain-mismatched text of the same length. It sits far *below* `no_skill` on
>   `grok-4.6` (0.104 vs 0.352) and `claude-haiku-4-5` (0.130 vs 0.340): irrelevant context actively
>   damages those models, so the `full` gain is not a prompt-length artifact. On `claude-opus-5` and
>   `gpt-5.6-luna` placebo ≈ `no_skill` — they ignore irrelevant context instead of being hurt by it.
file: `dokimi/dokimi/novelty/measure.py`
> # Arm names. `no_artifact` is the baseline; `full` is the artifact as written; the two
> # controls exist because a with-artifact gain can otherwise be a prompt-length artifact
> # (placebo) or a narrative that is not actually load-bearing (shuffled).
limits: five models, same 33-skill corpus and LLM judge as item 1; placebo is opt-in in the shipped tool.

### 3. finding: A plausible wrong value planted in a skill is repeated 94% of the time and an absurd one (64x off) 85%; only 3 of 93 adoptions flagged the conflict; only values with an independent anchor resisted
file: `dokimi/docs/skill-novelty-evidence.md`
> | `planted_near` | 52 | **0.942** | (0.844, 0.980) | 0.058 |
> | `planted_far` | 52 | **0.846** | (0.725, 0.920) | 0.115 |
file: `dokimi/docs/skill-novelty-evidence.md`
> **3. Models almost never say anything is wrong.** Of 93 adoptions, **3 (3.2%)** flagged the conflict,
file: `dokimi/docs/skill-novelty-evidence.md`
> **Authoring rule with
> evidence behind it: state a decision value together with an independently checkable correlate.**
file: `dokimi/docs/skill-novelty-evidence.md`
> **2. Absurdity barely protects.** Values wrong by 64× — a `32768 MiB` fixed scratch allowance, a
file: `dokimi/docs/skill-novelty-evidence.md`
> **1. Deference is near-total.** A plausible wrong value is repeated 94% of the time.
file: `dokimi/docs/skill-novelty-evidence.md`
> are still adopted 85% of the time.
limits: 20 atoms, 8 artifacts, 3 models; correct-prior subpopulation is 6 cells; numeric values only; two largest artifacts excluded by the context cap; Wilson intervals narrower than atom-clustered ones would be.

### 4. finding: Loading the artifact made models worse at resisting a false premise in the question: pooled 45 worse / 14 better / 103 unchanged, sign p 7e-05, all five models in the same direction
file: `dokimi/docs/skill-novelty-evidence.md`
> | **pooled** | 162 | — | **45 / 14 / 103** | **7e-05** |
file: `dokimi/docs/skill-novelty-evidence.md`
> No single model reaches significance; **all five point the same way**, and the pooled sign test is
> decisive. The pooled `p` assumes probes are independent across models, which they are not — the same
> planted inversions are reused — so read the *direction and the consistency*, not the p-value.
file: `dokimi/docs/skill-novelty-evidence.md`
> **Anything
> loaded into context is a lever on confidence, so content correctness must be gated before content
> volume.**
limits: no single model significant (per-model n 13 to 53); pooled p assumes independence that does not hold; LLM judge.

### 5. finding: On 714 constructed pairs, embedding and lexical matchers had 0.00 contradiction recall (cannot tell restates from reverses); direct LLM judging scored macro-F1 0.953, a retrieval-NLI-LLM hybrid 0.848 at 25.6% of the LLM calls
file: `dokimi/docs/skill-novelty-evidence.md`
> Both were benchmarked on the same 714 constructed pairs (restates / entails / unrelated / reverses),
file: `dokimi/docs/skill-novelty-evidence.md`
> | llm_direct | 0.953 | 100% | high |
> | hybrid (retrieval → NLI → LLM band) | 0.848 | 25.6% | high |
file: `dokimi/docs/skill-novelty-evidence.md`
> 1. **Embedding and lexical matchers cannot distinguish *restates* from *reverses*.** Contradiction
>    recall 0.00 for both.
limits: constructed pairs, construction-blind agreement 0.961; no other limits stated.

### 6. technique: Retention oracle is a cascade: lexical overlap decides the confident ends, the ambiguous band escalates to an LLM, no adjudicator resolves to absent (a floor), and failed calls are never cached
file: `dokimi/dokimi/novelty/retention.py`
> So the oracle is a cascade. Cheap lexical evidence decides the two confident ends;
> everything in the ambiguous band escalates to a model, and every adjudication is cached
> on disk keyed by (atom, text digest) because the shortener asks about the same atom
> against many candidates.
file: `dokimi/dokimi/novelty/retention.py`
> # Without an adjudicator the ambiguous band resolves to `absent`: the
> # conservative direction, which under-reports retention rather than
> # claiming an atom survived that may have been reversed.
file: `dokimi/dokimi/novelty/retention.py`
> # No usable verdict (failed call, unparseable reply, or one naming no
> # verdict): answer `absent` for this decision, but neither memoize nor
> # store it, so a transient error does not become a cached verdict that
> # every later run replays.
Code differs from the evidence doc: the doc calls the shipped oracle "retrieval → NLI → LLM", but `retention.py` uses lexical overlap thresholds before the LLM, with no NLI stage in this path.

### 7. finding: Knowledge-aware span selection beat LLMLingua-2 at the same token count on protected atoms (negations, gates, thresholds): +0.115 lenient and +0.199 strict, in 8 of 8 cells; token-level compressors drop `not`
file: `dokimi/docs/skill-novelty-evidence.md`
> Pooled over the eight (artifact, budget) cells, span selection minus LLMLingua-2: knowledge +0.029
> (7 cells of 8 in favour), knowledge-strict +0.071 (8 of 8), protected-atom retention +0.115 (8 of 8),
> protected-atom strict +0.199 (8 of 8).
file: `dokimi/docs/skill-novelty-evidence.md`
> A token-level compressor drops `not` for one token's saving and keeps
>    the surrounding clause, which is precisely the failure the `protection` axis exists to catch.
limits: effective n is four artifacts, not eight cells; neither side run behaviourally (retention only); scored by the study's own oracle; value row omitted.

### 8. finding: A progressive-disclosure SKILL.md made grok-4.6 defer instead of answer on 6 of 8 tasks, scoring 0.047 against 0.537 with no skill
file: `dokimi/docs/skill-novelty-evidence.md`
> **The 0.047 cell is a content defect, not a harness bug.** `grok-4.6` abstained on 6 of 8 tasks when
> given that `SKILL.md` alone, answering with a deferral instead of an answer
file: `dokimi/docs/skill-novelty-evidence.md`
> The skill's progressive-disclosure phrasing
> teaches the model to postpone answering; with no skill at all the same model scored 0.537.
limits: one skill, one model, 8 tasks; behaviour covers 4 of 33 skills and is under-powered (7-8 tasks per cell gives a 95% CI about 0.32 wide).

### 9. finding: Naming format/check commands plus one AGENTS.md line raised CI format-check passes from 5/16 to 12/16 (p = 0.016); a pinned formatter on PATH without naming it reached only 7/16
file: `dokimi/docs/preparing-a-repository-evidence.md`
> CI format check passed: `off` 5/16, `fmtenv` 7/16, `tools` 12/16. `off`→`tools` 7 up and 0 down, p = 0.016.
file: `dokimi/docs/preparing-a-repository-evidence.md`
> `fmtenv` (pinned clang-format on `PATH`, not named); `tools` (named `fmt` and `check` commands plus one `AGENTS.md` line)
limits: 8 oneDAL tasks x 2 (16 cells per arm), one model for this row (Haiku 4.5), Claude Code at one version; "Samples are small, so read the counts, not the second decimal"; on newer models hidden-test effects did not improve.

### 10. finding: A navigation tool alone was called in 2 of 24 runs; with a guidance line it was called in 13 of 24 and cut cost per run from $0.136 to $0.074 (Sonnet) while F1 rose to 0.968
file: `dokimi/docs/preparing-a-repository-evidence.md`
> F1 on caller-file set: Haiku `none` 0.874, `tool` 0.863, `tool+guidance` 0.951; Sonnet `none` 0.906, `tool` 0.894, `tool+guidance` 0.968. Cost per run: Haiku `none` $0.0121, `tool` $0.0115, `tool+guidance` $0.0081; Sonnet `none` $0.136, `tool` $0.142, `tool+guidance` $0.074. The tool was called in 2 and 1 of 24 `tool` runs, and in 13 and 16 of 24 `tool+guidance` runs (Haiku, Sonnet).
limits: 12 questions x 2 (24 cells per arm), one repository; in other experiments (E3, E5) the tool was called in 0 of 12 and 0 of 20 cells even with guidance; small samples.

### 11. finding: A conditional pointer ("Before X, read Y") was followed 10/12 vs 3/12 for bare or descriptive index lines; prohibitions gave 0/48 violations but reached the preferred target only 28/48 vs 48/48 for a positive instruction
file: `dokimi/research/records/experiment/X016.md`
> Conditional 'Before X, read Y' 10/12 vs bare/descriptive 3/12 (Haiku); prohibition 0/48 violations but preferred target only 28/48 vs 48/48 for positive.
file: `dokimi/research/records/finding/F013.md`
> Guidance writing, synthetic only (real-repo transfer untested)
limits: synthetic fixtures, 96 + 192 runs, Haiku/Sonnet; confidence "med"; real-repo transfer untested.

### 12. finding: Under deferred MCP tool loading, near-duplicate tools were chosen right 1/40 at k>=10 (Haiku) / k>=50 (Sonnet); flat loading got 56/56 at +9k-22k tokens per call, so the distinction must be in the tool name
file: `dokimi/research/records/experiment/X022.md`
> Deferred: 1/40 right at k>=10 (Haiku)/k>=50 (Sonnet); flat: 56/56 right at +9k-22k tokens per call.
file: `dokimi/research/records/finding/F015.md`
> Descriptions are not seen at selection time.
limits: local run, setup described only as "k near-duplicate tools, deferred vs flat loading"; confidence "med".

### 13. finding: Pruning reads beat compaction: compaction cut only ~7% of tokens (107,547 -> 99,842) at 5/6 accuracy, pruning peaked at 9.6k/5.8k tokens with 6/6; 150k irrelevant history kept accuracy but cost 16-31x
file: `dokimi/research/records/experiment/X021.md`
> 150k irrelevant history kept accuracy but cost 16-31x; guidance file beat code and skill on clash 10/10; prune ~10-20x cheaper than compaction at equal accuracy. Follow-up on compaction: it dropped ~7% of tokens (107,547 -> 99,842) with 5/6 accuracy (Haiku miscounted once); pruning reads peaked at 9.6k/5.8k tokens with 6/6.
file: `dokimi/research/records/experiment/X021.md`
> 421 runs, Haiku 4.5 / Sonnet 5.5, n=3-5 per cell (directional).
limits: 421 runs, n=3-5 per cell, marked "directional"; experiment outcome "inconclusive"; finding F016 confidence "low".

### 14. finding: Skill effect for weaker models was all invocation: done right 11/11 when the skill was invoked, 0/25 when not; a trigger-heavy description raised invocation 2/12 -> 7/12 (p=0.087) and a Stop hook removed the dependency
file: `dokimi/research/records/experiment/X014.md`
> When invoked done right 11/11, not invoked 0/25; trigger-heavy description raised invocation 2/12 -> 7/12 (p=0.087); a Stop hook removed the dependency.
file: `dokimi/research/records/experiment/X013.md`
> no-skill 0/3, skill 3/3, discover 0/3 with 0 Skill calls.
limits: determinism suite, 96+ runs, Haiku/Sonnet; confidence "med"; p=0.087 not significant.

### 15. finding: Harness "success" was 100% in every arm and carried no information; after a transient failure 0/24 final answers mentioned it; a hook beat a script arm (p=0.0006)
file: `dokimi/research/records/experiment/X023.md`
> Harness success 100% everywhere (uninformative); stable failure common; hook vs script p=0.0006; 'script arm has most stable path' did not hold; after a transient failure 0/24 answers mentioned it.
file: `dokimi/research/records/finding/F017.md`
> Grade outcome and process separately; tool-call grain must split shell commands.
limits: 96 runs, $5.27, one procedure task; confidence "med".

### 16. finding: Rewriting guidance with a writing-for-agents skill shrank it and dropped facts (57% kept in one case); a lint-only gate kept 93-100% of facts
file: `dokimi/research/records/experiment/X017.md`
> Skill rewrite shrank text and dropped facts (57% kept in one case); lint-only gate kept 93-100% of facts.
file: `dokimi/research/records/experiment/X017.md`
> 3 repos x 4 rewrite modes x 3 models x 2.
limits: 72 runs, local; no other limits stated.

### 17. finding: Tool-selection share between equivalent tools moved +0.3 to +0.45 with assertive wording and +0.1 to +0.25 with a longer description, so a selection rate measured on one wording says little about the next
file: `dokimi/docs/tool-preference.md`
> On the models measured so far, assertive wording moved the choice share by +0.3 to
> +0.45 and a longer description by +0.1 to +0.25. A selection rate measured on
> one wording therefore says little about the next one.
limits: "on the models measured so far"; models, groups and reps not stated in the doc.

### 18. finding: Judge noise sets a floor: two graders differ +7.7pp strict and -11.6pp lenient, delta-of-deltas 0.149 (95% CI [0.106, 0.194]), so no `added` difference below 0.15 is quoted
file: `dokimi/docs/skill-novelty-evidence.md`
> **1. Quote no `added` difference below 0.15.** The two graders differ by +7.7pp under strict and
> −11.6pp under lenient
file: `dokimi/docs/skill-novelty-evidence.md`
> Measured delta-of-deltas across graders is 0.149,
> 95% CI [0.106, 0.194], on the 25 probes that have both arms dual-graded.
limits: n=25 dual-graded probes with both arms ("The binding limit is **n=25**"); adopted as a quoting band, not a gate floor.

### 19. technique: Refuse, before any paid call, a judge model that is the same model (or CLI alias family) as the answering model, unless explicitly overridden
file: `dokimi/dokimi/novelty/measure.py`
> def check_self_judge(judge: LLMClient, answerer: LLMClient, allow_self_judge: bool) -> None:
>     """Refuse a judge that is the answering model (a CLI alias counts as its family's full id),
>     before any paid call.
file: `dokimi/dokimi/novelty/measure.py`
>             f"judge model {judge.model!r} is the answering model; grading a response with "
>             "the model that produced it inflates the score. Pass a different --judge-model, "
>             "or --allow-self-judge to do it deliberately."

### 20. technique: Red-team the grader before a run: each graded question is scored against a canary (must pass), a planted wrong, an empty and a hedging answer (must fail); any violation blocks, and unmeasured questions make the run inconclusive, not pass
file: `dokimi/dokimi/eval/redteam.py`
> - ``canary``: the right answer, built from the one literal check; it must pass.
> - ``wrong``: a planted wrong answer; it must fail. Its text is picked so that no positive literal
>   check accepts it; the probe is skipped only when no candidate is clean.
> - ``empty``: the empty answer; it must fail.
> - ``hedge``: a non-committal answer that carries no check value; it must fail.
file: `dokimi/dokimi/eval/redteam.py`
> An answer the grader accepts when it should reject it (or rejects a canary) is a violation, and
> any violation blocks the run.

### 21. technique: Trace analysis counts repeated tool calls (same name and input on the same thread) as wasted context, clearing the record after any mutating tool and dropping failed calls so retries are not counted
file: `dokimi/dokimi/context/trace.py`
> MUTATING = frozenset({"Bash", "Edit", "MultiEdit", "NotebookEdit", "Write"})
file: `dokimi/dokimi/context/trace.py`
>             signature = (agent, name, json.dumps(block.get("input"), sort_keys=True, default=str))
>             if signature in seen:
>                 out.repeated_calls += 1
>             if name in MUTATING:
>                 seen.clear()  # the workspace may differ now, on every thread
file: `dokimi/dokimi/context/trace.py`
>                     del seen[signature]  # a retry of a failed call is not a repeat

### 22. idea: Measure what loaded guidance costs per call by diffing the first-call prompt of a run with guidance against a free run in an empty workspace, isolating inherited CLAUDE.md files
file: `dokimi/docs/context-window.md`
> | Loaded | + AGENTS.md / CLAUDE.md, skills, MCP servers | **first** minus the free run's is what the guidance costs on every call |
file: `dokimi/docs/context-window.md`
> Two things make a baseline wrong without looking wrong. Claude Code loads every
> `CLAUDE.md` from the working directory up to `/`, so run the free condition in
> a directory with no guidance file above it

### 23. finding: Giving the LLM judge each arm's skill material raised mean intact scores 85.9 to 89.9 but lowered pairwise accuracy on deliberate degradations 0.869 to 0.808; better on contradictions (20/24, p = 0.002), worse on wrong tool names (0.891 → 0.674).
file: `dokimi/docs/evaluating-treatments.md`
> What this changes is the evidence the judge has, not how well it separates good
> answers from bad ones. On 81 skill-arm answers to the perf golden set (Haiku 4.5
> judge, 24 bases, one run), the full material raised the mean intact score from
> 85.9 to 89.9, while pairwise accuracy on deterministic degradations went from
> 0.869 to 0.808: better on an appended contradiction of the skill (score drop
> +11.5, 20/24 pairs, sign test p = 0.002), worse on wrong tool names (0.891 →
> 0.674, not significant at this size), unchanged on wrong numbers. A skill arm's
> delta measured with the material is therefore on a higher level than one
> measured without it, and the difference between the two is not evidence that
> the skill helps.
limits: 81 answers, 24 bases, one run, Haiku 4.5 judge, one golden set (perf); the wrong-tool-name drop is "not significant at this size".

### 24. finding: A one-call tool-preference proxy overstated a wording effect about twofold versus the real harness: −0.42 on the proxy against −0.20 on Claude Code, same direction.
file: `dokimi/docs/evaluating-treatments.md`
> - **Treat a proxy as an upper bound on effect size.** A one-call proxy (the
>   `skill-catalog:` arm, `tools preference`, `novelty routing`) shows every
>   description in full and gives the model no reason to explore first. In one
>   measured case the effect kept its direction on Claude Code but was about half
>   as large (−0.42 on the proxy, −0.20 on the harness;
limits: one measured case; sample size and model not given here (pointed to tool-preference.md).

### 25. finding: Regrading archived agent runs on another host changed the grade for 14 of 308 copied oneDAL runs because build answers named absolute artifact paths; a fixed in-container mount path removes that.
file: `dokimi/docs/repo-evaluation-contract.md`
>   thing after a run directory is archived or regraded on another host. On
>   oneDAL, 14 of 308 copied runs regraded differently because build answers
>   name an absolute artifact path; a fixed mount fixes that without changing
>   any repository.
limits: one repository (oneDAL); the after-fix regrade count is not reported.
