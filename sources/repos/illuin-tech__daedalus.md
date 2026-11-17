---
repo: illuin-tech__daedalus
url: https://github.com/illuin-tech/daedalus
commit: 2f78c7f9343926e2088a88907d61571079ec411e
studied: 2026-11-16
files_read: [README.md, blogpost/src/pages/index.astro, blogpost/src/data/tables.ts, blogpost/src/data/correlation.json, daedalus/core/config.py, daedalus/core/generation/accumulate.py, daedalus/core/generation/pipeline.py, daedalus/core/prompts/README.md, daedalus/core/prompts/consolidate.txt, daedalus/core/prompts/accumulation/memory_extraction.txt, daedalus/core/prompts/generation/judge.txt]
---
Research code for DAEDALUS, which builds an LLM agent's operational memory before deployment from self-generated practice tasks (no training tasks, no oracle verifier), evaluated on AppWorld, tau2-bench and AutomationBench against six memory baselines.

## Items

### 1. technique: Solver loop validates each heuristic: after every failure an extractor rewrites one heuristic and the solver retries with it; stop after 3 consecutive successes (keep) or 8 failures (give up)
file: `daedalus/core/generation/accumulate.py`
> The solver attempts the task from a fresh environment. After each failure the extractor
> writes (or revises) a single free-form heuristic from the failed trajectory, and the
> solver retries with it in context. The loop stops after `num_success_to_continue`
> consecutive successes (Ns) or `max_failures` failures (Nf). Successes never update the
> heuristic.
file: `daedalus/core/config.py`
>     max_failures: int = 8
>     num_success_to_continue: int = 3

### 2. technique: Self-play curriculum: an explorer emits a task with success conditions, an LLM judge grades solver attempts, and tasks solved without failing (too easy) or never solved (too hard) are refined up to 5 times
file: `daedalus/core/generation/pipeline.py`
>   1. the Explorer explores and emits a grounded, feasible task with success conditions;
>   2. the Solver loop (accumulate.py) attempts it, graded by the LLM judge (judge.py);
>   3. a task that is too easy or too hard is refined by the Explorer, up to
>      `max_refinements` times;
file: `daedalus/core/config.py`
>     max_refinements: int = 5  # Nr

### 3. finding: Self-generated memory adds +15.9, +10.0 and +4.3 mean success rate over no memory on AppWorld, tau2-bench and AutomationBench, pass^5 up to 2.2x; the same loop on curated training tasks is only 0.6, 2.5 and 4.0 points ahead
file: `blogpost/src/pages/index.astro`
>       <li><b>Best without training tasks.</b> +15.9, +10.0 and +4.3 MSR over no memory, pass^5 up to 2.2×, and ahead of PREPING everywhere.</li>
file: `blogpost/src/pages/index.astro`
>       <li><b>Self-generated tasks recover most of the benefit of curated ones.</b> Run on the training tasks, the same Solver loop (DAEDALUS-curated) ranks first; DAEDALUS is only 0.6, 2.5 and 4.0 MSR points behind it.</li>
file: `blogpost/src/pages/index.astro`
>       generates its own. The agent is GPT-5.4-mini, with GPT-5.4 for the auxiliary agents
>       (GPT-5.6 Luna and Terra on AutomationBench).
limits: agent GPT-5.4-mini only for main table; standard error over five inference runs; tau2 is retail domain only, AutomationBench Operations only; baselines are re-implementations.

### 4. finding: Cumulative ablation on AppWorld: heuristics from exploration alone hurt (35.7 vs 44.3 MSR); solver traces bring +15.8; the validate-until-3-successes loop adds +4.5 (59.0); guidelines and an environment survey cut generation cost 48%
file: `blogpost/src/data/tables.ts`
> export const ABLATION_BASELINE = { msr: v(44.3, 1.1), pass5: v(14.9, 2.8), inf: 3.2 };
file: `blogpost/src/data/tables.ts`
>   { id: "A", name: "Single Explorer", msr: v(35.7, 0.8), pass5: v(10.1, 2.3), inf: 3.5, gen: 5.2,
file: `blogpost/src/data/tables.ts`
>     note: "The Explorer now proposes tasks, and a heuristic is drawn from every Solver trajectory. <b>+15.8 MSR</b>: what is worth remembering lies in the agent's own attempts." },
>   { id: "D", name: "+ Solver loop", msr: v(59.0, 1.4), pass5: v(30.4, 3.6), inf: 3.3, accept: 86.7, refin: 183, gen: 210.4,
file: `blogpost/src/data/tables.ts`
>     note: "Heuristics are revised after each failure and kept only after three successes in a row. <b>+4.5 MSR</b>: validation removes the noisy lessons." },
file: `blogpost/src/data/tables.ts`
>     note: "A target distribution of tasks over the environment: 97.8% of sessions end with an accepted heuristic, and generation costs <b>48% less</b> than (D)." },
limits: AppWorld only; one generation run per row; MSR standard errors over five inference runs (e.g. row B 38.7 ± 3.6); rows E and F are within error of D on MSR.

### 5. finding: Injecting the whole consolidated memory at task start (60.2 MSR) beats top-5 per-turn retrieval by BM25 (52.0), embeddings (54.3) or random (51.7), and beats the unconsolidated whole memory (49.5), at the no-memory cost (3.2)
file: `blogpost/src/data/tables.ts`
>   { group: "Top-5 per turn", policy: "Random", dedup: "✓", consol: "✓", msr: v(51.7, 1.5), pass5: v(19.0, 3.0), cost: 4.1 },
>   { group: "Top-5 per turn", policy: "BM25", dedup: "✓", consol: "✓", msr: v(52.0, 1.3), pass5: v(22.0, 3.2), cost: 3.8 },
>   { group: "Top-5 per turn", policy: "Qwen3-Emb.", dedup: "✓", consol: "✓", msr: v(54.3, 1.6), pass5: v(24.4, 3.3), cost: 3.7 },
file: `blogpost/src/data/tables.ts`
>   { group: "Whole memory at start", policy: "All", dedup: "✗", consol: "✗", msr: v(49.5, 1.0), pass5: v(26.2, 3.4), cost: 4.9 },
file: `blogpost/src/data/tables.ts`
>   { group: "Whole memory at start", policy: "DAEDALUS", dedup: "✓", consol: "✓", msr: v(60.2, 0.9), pass5: v(32.1, 3.6), cost: 3.2, ours: true },
file: `blogpost/src/pages/index.astro`
>       embeddings and a random pick are all within error of each other. Retrieval ranks the
>       heuristics by their resemblance to the agent's current turn, but the heuristic the agent
>       needs often reads nothing like that turn: it warns about a mistake still to come, not
limits: AppWorld test_normal, GPT-5.4-mini agent, five runs; the authors' explanation for retrieval's weakness is an interpretation, not separately tested.

### 6. idea: Per-turn similarity retrieval is a poor fit for procedural lessons, because the heuristic an agent needs warns about a mistake still ahead and does not resemble the current turn; a small consolidated memory given whole at start avoids that mismatch
file: `blogpost/src/pages/index.astro`
>       <p>Give the agent the whole consolidated memory at the start of the task: it beats per-turn retrieval, at the inference cost of no memory.</p>

### 7. finding: A memory generated with one model family transfers: all nine generator-by-agent gains positive; GPT-5.4-mini gains +16.8 from the Qwen-generated memory vs +15.9 from its own
file: `blogpost/src/pages/index.astro`
>       All nine gains are positive. GPT-5.4-mini gains as much from the Qwen memory as from its own
>       (+16.8 vs. +15.9); DeepSeek-V4-Flash gains the least, from an 80.6% baseline that leaves
limits: AppWorld MSR only; three generator families; DeepSeek-V4-Flash gain from its own memory is +3.0 ± 3.0 (within error).

### 8. finding: Generated tasks work as a test-set proxy: on 81 generated AppWorld tasks vs test_normal, model ranking agrees with Kendall tau 0.8888888888888888, 34 of 36 model pairs concordant
file: `blogpost/src/data/correlation.json`
>   "generated_tasks": 81,
>   "real_runs_per_model": 5,
>   "generated_runs_per_model": 3,
>   "statistics": {
>     "msr": {
>       "tau": 0.8888888888888888,
>       "p": 0.00024250440917107584,
>       "concordant": 34,
>       "pairs": 36
limits: nine models; AppWorld only; absolute scores are higher on generated tasks because they were calibrated to the GPT-5.4-mini solver that generated them.

### 9. finding: The LLM judge that replaces the verifier agrees with benchmark verifiers at kappa > 0.7 and with itself across five calls at kappa > 0.8, with precision above recall (it errs toward rejecting successes)
file: `blogpost/src/pages/index.astro`
>       verifier (κ &gt; 0.7), and five calls on the same trajectory agree with each other
>       (κ &gt; 0.8). Its precision beats its recall everywhere: it rejects some successes rather
file: `blogpost/src/data/tables.ts`
>   { bench: "AppWorld", n: 168, precision: 0.943, recall: 0.846, kbench: 0.807, kinter: 0.848 },
>   { bench: "τ²-bench", n: 40, precision: 0.889, recall: 0.842, kbench: 0.749, kinter: 1.0 },
>   { bench: "AutomationBench", n: 70, precision: 0.863, recall: 0.807, kbench: 0.729, kinter: 0.902 },
limits: n = 168, 40 and 70 trajectories per benchmark.

### 10. finding: Memory generation is cheap to start and saturates: 5 sessions give more than half of the 90-session peak gain, and beyond 90 sessions success drops as memory keeps growing; a mini auxiliary model still adds 6.9 MSR (about half)
file: `blogpost/src/pages/index.astro`
>       Five sessions already bring more than half of the gain of the 90-session peak, so a useful
>       memory is cheap. Past 90 sessions, success drops while the memory keeps growing.
file: `blogpost/src/pages/index.astro`
>       With GPT-5.4-mini for every auxiliary agent, the solver's own model, DAEDALUS still adds 6.9
limits: one generation run evaluated at checkpoints, standard errors over five runs; AppWorld only.

### 11. technique: The judge prompt grades effects not narration, and treats a group outcome ("every", "all") as unmet unless the trajectory establishes the group's size, since a partial listing can look complete
file: `daedalus/core/prompts/generation/judge.txt`
> - Trust effects, not narration. A tool call that returns a success message
>   (optionally confirmed by a follow-up read) is sufficient evidence its effect
>   happened — you do NOT need every field re-printed. Conversely, the agent saying
>   "done" or otherwise signaling completion does NOT by itself prove anything.
file: `daedalus/core/prompts/generation/judge.txt`
>   A listing can come back partial and look complete, so N actions on one listing's N
>   results say nothing about the group's size. If the trajectory gives you no way to
>   establish that size, that outcome is UNMET — the benefit of the doubt above covers
>   ambiguous detail, never completeness.

### 12. technique: Consolidation prompt turns redundant per-task notes into atomic, deduplicated heuristics that keep exact tool and parameter names but drop task-specific recipes, sized by coverage vs minimality rather than a target count
file: `daedalus/core/prompts/consolidate.txt`
> 1. ATOMIC — each heuristic states exactly ONE lesson, in a sentence or two. No multi-lesson bullets.
> 2. DEDUPLICATE — when notes clearly restate the SAME lesson, emit it once in its sharpest form; if you are unsure whether two notes make the same point, keep both.
> 3. CONCRETE — preserve exact, fully-qualified tool / API / function names and parameter names EXACTLY as the notes give them, in whatever call syntax the environment uses. Concreteness is the whole point; never abstract a real call into vague advice.
> 4. GENERALIZABLE — state reusable mechanisms, not recipes welded to one task. DROP every "for this task / for this workflow" instruction and anything that only makes sense for one specific task's data.

### 13. technique: The extraction prompt rewrites the running memory rather than appending, and is shown what the agent's prompt already says so it does not spend bullets restating it
file: `daedalus/core/prompts/accumulation/memory_extraction.txt`
> If a memory already exists, rewrite it rather than appending: copy correct bullets unchanged, edit ones that need refining, drop ones this attempt proved wrong, and add bullets for what was just learned. Prefer a few sharp bullets over many vague ones.
file: `daedalus/core/prompts/accumulation/memory_extraction.txt`
> Do not spend a bullet restating any of this — it is in the agent's prompt whether you write it
> or not, and a bullet that repeats it crowds out the lesson this attempt actually taught. Write
