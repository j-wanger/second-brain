---
repo: shangliy__lineage-is-memory
url: https://github.com/shangliy/lineage-is-memory
commit: 66141bbe0b7f9f5abbc4714a78cba32b9774c557
studied: 2026-11-16
files_read: [README.md, benchmarks/evolution/README.md, benchmarks/evolution/anchoring.py, benchmarks/evolution/prompt_anchoring.py, paper/preregistration-en.md, paper/paper.tex]
---
Code, run logs and pre-registrations for a paper on LLM-guided prompt/program evolution that separates parent inheritance (lineage) from feedback disclosure (which failures the proposer sees), with comparisons against GEPA 0.0.7.

## Items

### 1. idea: In iterative LLM optimization, building on the best parent acts as memory: facts the feedback reveals accumulate in the candidate across generations, and solved error modes drop out of later failure lists
file: `README.md`
> In LLM-guided prompt evolution, *building on the best parent* (lineage) is the main
> lever, and it works as memory: facts the feedback reveals accumulate in the prompt
> across generations, but only if the proposer is asked to write them in.
file: `paper/paper.tex`
> parent inheritance rapidly closes this gap as solved error modes are
> retained in the candidate and filtered from subsequent failure lists.

### 2. finding: Lineage main effect +0.238 [+0.224, +0.252] over 7 tasks on gpt-4.1-mini and +0.222 on claude-haiku-5-5 (5 tasks); parent with four raw failures beats seed-reset with clustered summary of all failures by +0.157; a stronger proposer (gpt-4.1) gives -0.019
file: `README.md`
> | lineage main effect, 7 tasks | +0.238 [+0.224, +0.252] |
> | same on claude-haiku-5-5, 5 tasks | +0.222 [+0.204, +0.239] |
file: `README.md`
> | stronger proposer (gpt-4.1) over gpt-4.1-mini, parent-first | -0.019 [-0.053, +0.014] |
file: `paper/paper.tex`
>   \texttt{seed-clustergold}: showing just four raw failures under parent
>   inheritance still beats \texttt{seed-clustergold} by +0.157. Upgrading
file: `paper/paper.tex`
> Several constraints bound our conclusions. First, five of the seven
> primary tasks and \texttt{replies} are constructed by withholding rules
> from the seed, which favors cross-round accumulation; on the two public
> extension tasks, \texttt{banking77} and \texttt{bbh\_ste}, the pooled
> lineage effect is smaller at +0.088 versus +0.225 across the same four
limits: pre-registered; 10 seeds per cell; budget 8 evaluations (prompt) / 12 (code); constructed tasks favor accumulation, lineage effect on public benchmarks only +0.088; two model families; 267 aborted runs quarantined and re-run.

### 3. finding: One sentence telling the proposer the task model never sees feedback, so copy revealed facts into the prompt, lifted Banking77 parent-lineage from 0.372 to 0.856 (vs GEPA 0.664, 2.3x fewer tokens) but cost 0.061 on BBH salient-translation-error detection
file: `benchmarks/evolution/prompt_anchoring.py`
> CARRY_FACTS = (
>     " The task model sees only this prompt, never the feedback: copy every task-specific"
>     " fact the feedback reveals (for example the exact expected labels or formats) into"
>     " the prompt."
> )
file: `benchmarks/evolution/README.md`
> | parent, first-k | 0.372 | 5.6 | 38.7k |
> | GEPA 0.0.7 mb3 | 0.664 | 9.0 | 106.9k |
> | seed + carry-facts | 0.317 | 4 | |
> | parent + carry-facts | 0.856 | 11.7 | 45.8k |
file: `README.md`
> | Banking77 held-out: parent + carry-facts vs GEPA 0.0.7 | 0.856 vs 0.664, 2.3x fewer tokens |
file: `benchmarks/evolution/README.md`
> the six options are already in the seed prompt, the sentence cost 0.061 held-out,
> so turn it off for fixed-option reasoning tasks.
limits: gpt-4.1-mini, 10 runs per cell; fix designed after inspecting Banking77 logs (post hoc in design); Banking77 subsampled to 12 intents; GEPA comparison is system-level; without lineage the sentence does little (seed + carry-facts 0.317).

### 4. finding: The failures shown act as a spec and can crowd out the proposer's prior: with the first four duration failures (all unit suffixes) 0/55 haiku proposals handled ISO 8601 vs 27/55 with no feedback; swapping one shown failure for an ISO case gave 55/55
file: `benchmarks/evolution/README.md`
> Shown failures act as a spec. On duration the first four failures are all unit
> suffixes (`'90'`, `'1h30m'`, `'1h 30m 15s'`, `'3d'`); with them, no haiku proposal
> (0/55) handled ISO 8601, against 27/55 with no feedback at all, and swapping one
> shown failure for an ISO case gave 55/55. On size, separators (`"1,024"`) were
file: `benchmarks/evolution/README.md`
> labels. Sonnet covered every format with or without feedback, so the effect needs a
> proposer whose prior does not already cover the spec. With parent lineage every run
> solved the search set either way (median 6–8k proposer tokens), since later rounds
limits: claude-haiku-5-5, 5 runs per cell, budget 12; seed lineage only; effect absent with Sonnet and with parent lineage.

### 5. technique: Label-free "diverse" failure reveal: keep the first failure, then greedily add the failure whose input shape (digits to 9, letter runs to a/A) has the largest edit distance to those already picked
file: `benchmarks/evolution/anchoring.py`
> - ``diverse``: the first failure, then greedily the failure whose input has the
>   largest edit distance to those already picked, after mapping digits to ``9`` and
>   letter runs to ``a``/``A``. Label-free: it needs only the failing inputs.
file: `benchmarks/evolution/anchoring.py`
>     shapes = [shape(f) for f in failures]
>     picked = [0] if failures else []
>     while len(picked) < min(SHOW, len(failures)):
>         rest = [i for i in range(len(failures)) if i not in picked]
>         picked.append(
>             max(rest, key=lambda i: (min(dist(shapes[i], shapes[j]) for j in picked), -i))
>         )

### 6. finding: Diverse failure selection helps single rewrites from the seed (seed-diverse minus seed-first +0.061) but not under parent lineage (parent-diverse minus parent-first -0.007); which sample wins depends on what the proposer already knows
file: `paper/paper.tex`
> Seed row within-row contrasts: \texttt{seed-diverse} \(-\) \texttt{seed-first} / \texttt{seed-clustergold} \(-\) \texttt{seed-first} & +0.061 {[}+0.046, +0.077{]} / +0.156 {[}+0.122, +0.188{]} & +0.086 / +0.217 \\
file: `paper/paper.tex`
> Parent row within-row contrasts: \texttt{parent-diverse} \(-\) \texttt{parent-first} / \texttt{parent-clustergold} \(-\) \texttt{parent-first} (\(\mathcal{H}_{S2\text{-gold}}\)) & -0.007 {[}-0.025, +0.012{]} / -0.018 {[}-0.053, +0.010{]} & -0.010 / -0.022 \\
file: `benchmarks/evolution/README.md`
>   4) and the random minibatch does best. Which sample wins depends on what the
>   proposer already knows.
limits: gpt-4.1-mini main grid, seven tasks, 10 seeds; `diverse` uses surface Levenshtein distance; on size with gpt-4.1-mini diverse did not win.

### 7. finding: In GEPA the proposer (reflection) is only 1–12% of tokens; validation and minibatch gating consume the rest, and on a task one reflection solves GEPA spends 64–82% of tokens re-checking an already-solved prompt; evolve stops when the search set is solved
file: `benchmarks/evolution/README.md`
> - On a task one reflection solves (dates), GEPA keeps checking the solved prompt
>   on minibatches until the budget runs out: about 48 of them, 64–82% of its tokens,
>   spent after the search set already scores 1.0. `evolve` stops at that point.
file: `benchmarks/evolution/README.md`
> - The proposer is 1–12% of the tokens. The difference from `evolve` is
>   evaluation, not reflection.
file: `benchmarks/evolution/README.md`
> These replace the estimates above: GEPA needs about 4× (gpt-4.1-mini) and 2.3×
> (haiku) the tokens `evolve` with the diverse sample needs to solve the search set.
limits: traced reruns, 5 runs per cell, mostly gpt-4.1-mini; GEPA 0.0.7; GEPA reruns are a second set of 5 seeds differing within intervals; comparison is system-level.

### 8. finding: GEPA's best prompts were 1.2–7 times longer than evolve's, which makes every task-model call dearer after deployment too (e.g. gpt-4.1-mini 1953 vs about 360 characters)
file: `benchmarks/evolution/README.md`
>   budget. GEPA's best prompts are also 2–5 times longer (gpt-4.1-mini 1953 against
>   about 360 characters, haiku 3165 against about 900), which makes each task-model
>   call 2–3 times dearer, then and after deployment.
file: `benchmarks/evolution/README.md`
>   comparable settings (about 2–4 times); on dates with haiku it spent less. Its
>   best prompts were longer in all six (1.2–7 times).
limits: 5 runs per cell; gpt-4.1-mini and claude-haiku-5-5; GEPA 0.0.7 at matched task-call budget.

### 9. finding: Re-evaluating the winner (`confirm`) always shrinks the winner's curse but costs budget: at noise sd 0.1, reported-minus-true drops from +0.228 to +0.078, while at noise 0 it lowers true quality from 0.953 to 0.749
file: `benchmarks/evolution/README.md`
> | 0 | 0 | 0.953 ± 0.008 | +0.000 |
> | 0 | 2 | 0.749 ± 0.004 | +0.000 |
file: `benchmarks/evolution/README.md`
> | 0.1 | 0 | 0.511 ± 0.004 | +0.228 |
> | 0.1 | 4 | 0.526 ± 0.003 | +0.078 |
file: `benchmarks/evolution/README.md`
> `confirm` always shrinks the winner's curse (the reported best overstates less), but
> it spends budget on re-evaluation, so the true quality found goes down when noise is
> small relative to the mutation steps and goes up only a little when noise is large.
limits: simulation with no model: scalar quality, mutations N(-0.01, 0.03), Gaussian evaluator noise, budget 60, greedy selection, 200 runs per cell.

### 10. instance: Pre-registration of hypotheses, thresholds and refutation rules before each batch, timestamped and append-only, with failed tests reported rather than dropped (unmeasured)
file: `paper/preregistration-en.md`
> The pre-registrations were written in Chinese in `09-experiments.md` before each batch of runs, timestamped, and only appended to afterwards; each protocol was also registered with its success threshold in `experiments.json`.
file: `paper/preregistration-en.md`
> - Outcome: F1, F2 and F4 hold; F3 fails (−0.061 [−0.119, −0.006]) and is reported in §4.8.
