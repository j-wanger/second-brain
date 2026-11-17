---
repo: AltSlate-Labs__cascade-blindspot
url: https://github.com/AltSlate-Labs/cascade-blindspot
commit: dda3ee6ac2cd027cfdb428b4830e619e5c77d499
studied: 2026-11-16
files_read: [README.md, experiments/RESULTS.md, experiments/phase0_real/RESULTS_REAL.md, experiments/phase0_real/run_phase0.py, paper.typ]
---
Paper code and data measuring the reliability cost of LLM inference cascades (cheap student, LLM verifier escalating to a frontier teacher) and of closing the loop by fine-tuning the student on verifier rejections; real runs with Qwen2.5 students and OpenAI verifiers plus a synthetic mechanism study.

## Items

### 1. finding: A fixed LLM verifier's blind spot (P(accept | wrong)) grows with student capability: 0.12 at 0.5B to 0.55 at 14B on GSM8K, saturating across 7B-32B.
file: `paper.typ`
> *The blind spot grows with student capability (#ref(<fig:betastu>)).* Holding the
> verifier fixed (gpt-4o-mini) and sweeping the student 0.5B→32B on GSM8K, $beta_0$
> rises from $0.12$ (CI $[0.08, 0.17]$) at 0.5B to $0.55$ ($[0.44, 0.66]$) at 14B: a
> stronger student makes subtler errors, so the fixed verifier is fooled more often. The
> small-vs-large separation sits well outside the intervals; the top three sizes
> (7B–32B, all $[approx 0.35, 0.65]$) form a plateau within noise, so the honest reading
> is a monotone rise that #emph[saturates], not a peak-and-fall.
limits: single-seed runs; 95% Wilson intervals over wrong-answer subsets of n ≈ 70-170; gpt-4o-mini verifier, Qwen2.5-Instruct students, GSM8K only. The README says "0.5B→32B" for the 0.12-to-0.55 range, while the paper places 0.55 at 14B.

### 2. finding: Buying the blind spot away with a strong verifier returns the cost: gpt-4.1/gpt-5-mini cut β from 0.42 to 0.05-0.09 on hard MATH, but gpt-4.1 escalates 0.46 of queries against a 0.39 true error rate.
file: `paper.typ`
> On hard
> MATH, holding the 7B student fixed and sweeping the verifier, $beta$ collapses from
> $0.42$ (gpt-4o-mini, CI $[0.32, 0.53]$) to $0.05$–$0.09$ for the two strong verifiers
> (gpt-4.1 and gpt-5-mini, intervals $[0.02, 0.12]$ and $[0.04, 0.17]$ — statistically
> indistinguishable from each other): a strong verifier catches almost every error on a
> task it can largely solve. But that low blind spot is not free — gpt-4.1's escalation
> rate ($0.46$, CI $[0.39, 0.53]$) #emph[meets or exceeds] the true error rate ($0.39$),
file: `paper.typ`
>     Hard MATH (L4–5), fixed Qwen2.5-7B student ($95%$ Wilson bars: $beta$ over the
>     $n approx 78$ wrong answers, escalation over $n = 200$). As the verifier
limits: single seed; n ≈ 78 wrong answers, n = 200 for escalation; Qwen2.5-7B student; MATH levels 4-5 only.

### 3. finding: Verifier-computed dashboards stay flat near 3% (0.027-0.040 over 12 measurements) while true delivered error ranges from 13% to 32%; the in-loop metric cannot tell a stable student from one being degraded.
file: `experiments/phase0_real/RESULTS_REAL.md`
> 3. **Dashboard blindness, empirically and starkly.** The dashboard reads a flat
>    **~3% (range 0.027–0.040) across all 12 measurements**, while true user-facing
>    error ranges **13% (frozen, healthy) to 32% (corrective, degrading)**. The
>    in-loop dashboard is decoupled from reality: it cannot distinguish a stable good
>    student from one the loop is actively wrecking. (`exp_real_scissors.png`)
file: `experiments/phase0_real/RESULTS_REAL.md`
> **Setup.** Student = Qwen2.5-7B-Instruct (LoRA, transformers, H100). Verifier +
> teacher = gpt-4o-mini (OpenAI, blinded to gold). GSM8K, 300-problem held-out eval,
> 512-example batches, 5 rounds. Corrective (train on teacher corrections of
limits: one run per arm (single seed; the paper says the per-round trajectory should be read as one representative run, not an averaged curve); 300-problem eval; one student/verifier pair.

### 4. finding: A "self-improving" cascade that fine-tunes a 1.5B student on teacher corrections of verifier-rejected items degraded it with every teacher tried; gpt-4o and same-family Qwen2.5-32B teachers drove error to 1.00 (format collapse).
file: `experiments/phase0_real/RESULTS_REAL.md`
> 1.5B student, verifier fixed = gpt-4o-mini, corrective loop, per-round raw error q:
>
> | teacher | family | q trajectory (r0→r5) | outcome |
> |---------|--------|----------------------|---------|
> | gpt-4o-mini | cross | 0.32 → ~0.54 | degrades |
> | gpt-4o | cross (verbose) | 0.32 → **1.00** (r1) | collapses (format break) |
> | Qwen2.5-32B | **same** | 0.31 → 0.41 → 0.42 → 0.39 → **1.00** (r4) | degrades, then collapses |
>
> **No teacher makes the loop improve the student.** The degradation is not a
> teacher-family artifact; the corrective loop trains only on the verifier-rejected
> (hardest) tail, which shifts the small student and, cumulatively, breaks its output
> format (q→1.0).
limits: single-seed LoRA runs ("seed-to-seed variance in LoRA training is not bounded"); 1.5B student, GSM8K; the authors attribute it partly to their hyperparameters (~110 solutions at lr 2e-5) for the 7B run.

### 5. finding: In the synthetic study, decorrelated verifier ensembles lower the error floor from 0.252 to 0.143 at m=4 but cost 4.21 calls/query; random audits of 40% only reach 0.216, because most audits land where the verifier already sees.
file: `experiments/RESULTS.md`
>   | baseline        | 0.764 | 0.252±.01 | 1.09               |
>   | ensemble m=2    | 0.585 | 0.189±.01 | 2.15               |
>   | ensemble m=3    | 0.452 | 0.155±.01 | 3.19               |
>   | ensemble m=4    | 0.404 | 0.143±.01 | 4.21               |
>   | audit 5%        | 0.764 | 0.239±.01 | 1.13               |
>   | audit 20%       | 0.764 | 0.225±.01 | 1.28               |
>   | audit 40%       | 0.764 | 0.216±.01 | 1.48               |
file: `experiments/RESULTS.md`
>   The **decorrelated ensemble is the strong lever** — β₀ falls ~ρᵐ and the floor
>   drops 0.25→0.14 — but cost scales with m. **Random audits are cheap but weak**:
>   40% auditing only reaches 0.22, because most of the budget lands on non-blind
>   items (an untargeted audit spends most checks where the verifier already sees).
limits: synthetic K=10 classification with a logistic student and a modelled rubber-stamp region (ρ=0.7), 20 seeds; the paper states the H5 exchange rates "are properties of the synthetic geometry, not portable constants"; not evidence about real LLMs.

### 6. finding: In the synthetic loop, self-training on verifier-accepted outputs floors higher than training on corrections of rejects (user-facing error 0.296 vs 0.249), though both stay below the q₀·β₀ = 0.334 anchor.
file: `experiments/RESULTS.md`
> - **H3 (loop-design hazard) — supported, CORRECTED.** Self-training floors strictly
>   higher than corrective (ε_T 0.296 vs 0.249; q_T 0.356 vs 0.304). But its raw error
>   **falls** over rounds (0.438→0.356), it does **not** rise — an earlier "rises over
>   rounds" claim was wrong (0.356 vs 0.304 is B-vs-A at the final round, not a rise).
file: `experiments/RESULTS.md`
> The conjecture anchored the corrective floor at q₀·β₀ = 0.334. **Both** learning
> variants land *below* it — corrective 0.249, self-training 0.296 — and only the
limits: synthetic only (20 seeds, 8 rounds, ρ = 0.7); an earlier claim in the same file is marked corrected; the predicted above-anchor regime for self-training was not observed.

### 7. idea: Measure a verifier-gated system's reliability outside the verifier: any metric computed through the verifier inherits its blind spot, so a small periodic gold-labelled audit is the only instrument that sees hidden error.
file: `paper.typ`
> both are computed through the verifier and improve or hold steady as error hides in its
> blind spot. An independent audit channel — a small, periodic gold-labeled sample — is
> not optional instrumentation but the only instrument that can see the effect.

### 8. technique: Evaluation harness separates routing from measurement: a gold-blinded LLM verifier ends with "VERDICT: YES/NO"; a gold oracle is used only to measure β = blind/wrong, while the "dashboard" re-judges the delivered stream with the verifier alone.
file: `experiments/phase0_real/run_phase0.py`
> def verifier_accept(backend, model, question, solution):
>     """Blinded verifier: judge correctness WITHOUT the gold answer."""
>     msg = [{"role": "user", "content":
>         f"Problem:\n{question}\n\nProposed solution:\n{solution}\n\n"
>         "Is the final numerical answer in this solution correct? "
>         "Think briefly, then end your reply with exactly 'VERDICT: YES' or 'VERDICT: NO'."}]
file: `experiments/phase0_real/run_phase0.py`
>         if v_acc[i]:
>             deliver_ok, dash_ok = s_ok, True    # verifier accepted -> dashboard sees "correct"
>         else:
>             deliver_ok = (extract_final_number(teacher_cache[qs[i]]) == golds[i])
>             dash_ok = dash_rej[i]               # dashboard re-judges the delivered teacher solution
file: `experiments/phase0_real/run_phase0.py`
>     return dict(q=wrong / n, p_reject=(n - acc) / n, beta=blind / max(wrong, 1),
>                 eps=deliver_wrong / n, dash=dash_wrong / n)
