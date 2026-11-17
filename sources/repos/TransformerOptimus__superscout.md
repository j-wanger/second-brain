---
repo: TransformerOptimus__superscout
url: https://github.com/TransformerOptimus/superscout
commit: af038e15f5ba7eabe9fcdd1ec683b368b1d4bd13
studied: 2026-11-16
files_read: [README.md, paper/main.tex, paper/sections/00_abstract.tex, paper/sections/01_introduction.tex, paper/sections/03_problem_setup.tex, paper/sections/04_system.tex, paper/sections/05_training.tex, paper/sections/07_results.tex, paper/sections/08_calibration.tex, paper/sections/09_limitations.tex, code/gate/verify_strip.py, code/router/infer.py, code/router/router_spec.json, code/scout/episode.py, code/scout/dialect.py, code/scout/prompts/system_prompt.txt, code/scout/prompts/forced_handoff_nudge.txt, code/scout/prompts/malformed_turn.txt]
---
Paper source, code and receipts for SuperScout: a 7B search agent scouts a repository and writes a structured handoff, its reproduction claims are sandbox-verified, and a router picks one of four frontier fixer models to write the patch, aiming to match the best model's solve rate at lower cost.

## Items

### 1. finding: On three SWE benchmarks, solve sets of weaker models are largely nested inside the strongest model's (containment 0.941, 0.912, 0.773), and no learned router beat always picking the strongest model, so routing pays for cost, not accuracy
file: `paper/sections/03_problem_setup.tex`
> First, solve sets are strongly nested: the tasks a weaker model solves
> are largely a subset of those the strongest model solves.  Measured as set
> containment, the overlap is 0.941, 0.912, and 0.773 across the three
> benchmarks.  Nor is this an artifact of comparing cheap models with
> frontier ones: replaying pools built from frontier models alone, one per
> lab, leaves containment at 0.90 to 0.93.
file: `paper/sections/03_problem_setup.tex`
> Second, no learned router we tested exceeded the solve rate of
> always picking the strongest model; every observed gap fell within noise.
limits: replay over public per-task results of SWE-bench Verified, Multilingual and Pro; router families k-NN, logistic/MLP heads, clustering, language rule; "every observed gap fell within noise".

### 2. finding: Scout-then-route matched the best solo model (159 vs 158 of 266) at $0.230 vs $1.274 per solve, but a no-router ablation (always the cheapest fixer plus handoff) also solved 159 at $0.227, so the handoff, not routing, carried the result
file: `paper/sections/07_results.tex`
> \sysname solves 159 of 266 tasks (59.77\%) at a total cost per solve of
> \$0.230.  The pool's best single model, \fxopus run solo, solves 158 of
> 266 (59.40\%) at \$1.274 per solve.
file: `paper/sections/07_results.tex`
> The no-router ablation sends every task to \fxkimi with the handoff and
> no routing decision at all, also solving 159 of 266 at \$0.227 per
> solve.  The calibrated router concentrates 263 of 266 tasks on the
> cheapest fixer and adds no solves over this ablation;
limits: single benchmark (SWE-bench Pro Python slice, 266 tasks, three repositories); "a one-task edge"; authors claim a match, not a win; ablation parity "is a property of this task pool"; costs are list-price snapshots; system cost all-in vs solo API-only.

### 3. technique: Verify-then-strip: before any fixer sees the handoff, the searcher's claimed reproduction command is rerun at the base commit; if it exits 0 despite claiming reproduced:true, the whole repro block is removed
file: `code/gate/verify_strip.py`
> - claim reproduced:true BUT the command PASSES (rc 0)   -> claim is FALSE -> STRIP the <repro>
>     block (a misleading "I reproduced it" would poison the fixer's prompt).
file: `code/gate/verify_strip.py`
>     # claim false -> strip the repro block
>     a, b = p["repro_span"]
>     cleaned = handoff_text[:a] + handoff_text[b:]

### 4. finding: A small search agent's self-reported reproductions are mostly false: of 266 handoffs, 249 claimed a verified reproduction, only 50 (20%) were genuine and 174 (70%) false; forced handoffs 9% genuine vs 22% spontaneous
file: `paper/sections/07_results.tex`
> Of 266 handoffs, 249 included a claimed verified reproduction of the
> bug.  Replaying every claim inside the task sandbox revealed that only
> 50 of them (20\%) were genuine, while 174 (70\%) were demonstrably
> false.  The guard stripped every false claim before any fixer saw it.
> Forced handoffs overclaimed more aggressively: just 9\% of their
> reproduction claims were genuine, compared with 22\% for spontaneous
> handoffs.
file: `paper/sections/07_results.tex`
> Appendix~\ref{apx:verify-strip}); we did not run a pass-through arm, so
> the guard's contribution to the headline is an inference from this
> claim census rather than a measurement (\S\ref{sec:limitations}).
limits: one model (SuperScout-7B), single sampled draw; no pass-through arm, so the guard's effect on solve rate is not measured; calibration set gave 32% genuine / 56% false.

### 5. finding: A searcher's handoff redistributes rather than adds ability: it lifted three weaker fixers (+5.1, +4.0, +2.0 pp) and dropped the strongest from 60.6% to 56.6%; pooled +1.8 pp, not significant
file: `paper/sections/08_calibration.tex`
> The handoff lifted the three weaker fixers: \fxopus rose from 48.5\% to 53.5\% ($+5.1$\,pp, $p=0.125$), \fxkimi from 52.5\% to 56.6\% ($+4.0$\,pp, $p=0.481$), and \fxflash from 55.6\% to 57.6\% ($+2.0$\,pp,
> $p=0.774$).
> The strongest fixer, \fxgpt, moved in the opposite direction, dropping from 60.6\% to 56.6\% ($-4.0$\,pp, $p=0.424$).
> Pooled across all four, the effect is $+1.8$ percentage points with a 95\% confidence interval of $[-1.0, {+}4.5]$ and $p=0.401$, not statistically significant.
limits: N=99 paired tasks; "every per-fixer test is underpowered"; no contrast reaches significance; 100 fresh 2026 Python bugs.

### 6. finding: Router features from the searcher's hidden state raised cost saving at matched solve rate from 30.5% to 34.3%, while adding handoff-text features collapsed it to 8.0% and 9.4%; the handoff helps fixers but hurts the router
file: `paper/sections/08_calibration.tex`
> Variant~A, using task text alone, saves 30.5\% on total cost per solve at a matched solve rate.
> Adding \modelname's hidden states produces variant~C, the routing blend, raising the saving to 34.3\%.
> The two variants that incorporate handoff-text features tell a sharply different story: variant~B collapses to 8.0\% and variant~D to 9.4\%.
file: `paper/sections/08_calibration.tex`
> As an outcome predictor, the hidden state reaches an AUC of 0.600 (fold-stable in four of five folds), while handoff text manages only 0.510.
limits: offline simulation on N=99 calibration labels; the C-versus-A gap "holds in only three of five folds"; hidden-state effect not separable from threshold shifting.

### 7. finding: For a small search agent, sampling at temperature 0.9 beat greedy decoding on find rate 0.1104 to 0.3058 (2.65x), mainly by raising handoff emission from 0.213 to 0.718 at an 18% per-handoff recall cost
file: `paper/sections/05_training.tex`
> but about inference. On a 450-task held-out exam, greedy decoding finds the
> right files at a rate of 0.1104. A single sampled draw at temperature 0.9
> reaches 0.3058, a 2.65$\times$ gain after matching for infrastructure timeouts.
file: `paper/sections/05_training.tex`
> spends: the searcher's emission rate rises from 0.213 to 0.718
> (3.4$\times$), while recall per emitted handoff falls from 0.517 to
> 0.426, an 18\% quality cost (Appendix~\ref{apx:vault}). Sampling trades
limits: 450-task held-out exam ("n=426 of 450" in the figure caption); single draw; the runs are not part of this release per README.

### 8. technique: Search episode caps each observation at 8000 chars (head and tail kept) and, on overflow, keeps system prompt, issue and newest turns, dropping the oldest middle turns behind a visible truncation marker
file: `code/scout/episode.py`
> MAX_OBS_CHARS = 8000                  # observation cap (head + tail kept)
file: `code/scout/dialect.py`
>     Frozen context-overflow policy (training == live episodes). `flat` = render_for_training output:
>     [system, user(issue), ...exploration turns..., assistant(handoff)]. If it exceeds the window,
>     KEEP system + issue + the FULL final handoff + as many of the MOST RECENT turns as fit, and
>     drop the oldest middle turns, inserting one visible TRUNCATION_MARKER line at the cut.

### 9. technique: When the 40-turn budget ends without a handoff, one extra turn demands it ("Stop exploring now"); such handoffs are tagged forced and never pooled with spontaneous ones in reporting
file: `code/scout/episode.py`
> MAX_TURNS = 40
file: `code/scout/episode.py`
>         # Forced emission: turn budget spent (or model error) with no handoff -> one last request
>         # for the handoff. Tagged "forced"; never pool with spontaneous handoffs.
file: `code/scout/prompts/forced_handoff_nudge.txt`
> Stop exploring now. Based on everything you have seen so far, emit your final handoff immediately

### 10. technique: Resume router: each fixer is summarized by solved/failed embedding centroids plus base rate; a logistic head scores P(solve) and the task goes to the first fixer in cheap-first order clearing theta 0.3, else an anchor model
file: `code/router/router_spec.json`
>   "theta": 0.3,
file: `code/router/router_spec.json`
>   "route_rule": "first fixer in cheap_order with P(solve) >= theta, else anchor",
file: `code/router/infer.py`
>     pick = next((m for m in cheap if p_blend[m] >= theta), anchor)

### 11. finding: Harness protocol choices move solve rates by points: auto-submit at the 50-call cap rescued 24 of one model's 158 solves and 33 of another's 139, roughly 9 to 13 points
file: `paper/sections/07_results.tex`
> The auto-submit-at-cap mechanism rescued 24 of \fxopus's 158 solves and
> 33 of \fxgpt's 139.  Without it, both frontier models' solve rates would read
> roughly 9--13 percentage points lower.
> The 50-call cap binds often: it was reached in 36.5\% of \fxgpt
limits: SWE-bench Pro Python-266, capped budget tier; "All absolute solve rates reported here are specific to the capped, silent-budget, auto-submit evaluation tier".
