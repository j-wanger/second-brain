---
repo: veriker__admit-only-what-rederives
url: https://github.com/veriker/admit-only-what-rederives
commit: 2641c748f9556cb955da26bdf64a0ce148539fd8
studied: 2026-11-16
files_read: [README.md, EXPERIMENT_ARC_NOTE.md, exp_z5/SYNTHESIS_RD.md, exp_z5/SYNTHESIS_PIPE.md, exp_z5/SYNTHESIS_KSWEEP.md, exp_z5/SYNTHESIS_LOCALIZE.md, exp_z5/run_pipe.py, exp_h/H3_REPORT.md, runs_y/EXPERIMENT_Y_POWER_REPORT.md, exp_z4/SYNTHESIS_Z4.md, exp4/registry.py]
---
The experimental record (preregistrations, deterministic scorers, frozen reports) behind a study of trust surfaces in persistent agents: agent-written skills, cross-session memory and "tests pass" verdicts are admitted only when a host-side gate re-derives the result on held-out inputs, compared against self-verification, labels and unaided agents on Claude Haiku and Sonnet.

## Items

### 1. finding: Exogenous re-derivation beats self-verification: a gate recovered 0.64 of unaided failures versus 0.00 for self-verify (86/86 wrongly declared "VERIFIED"); untruthful nagging recovered 0.12 and broke 77 of 114 correct answers.
file: `exp_z5/SYNTHESIS_RD.md`
> | **Self-verify** (endogenous) | **0.00** | 1.0 | no (0/114) — it just quits |
> | **Gate** (bare re-derivation reject) | **0.64** | 2.2 | no — stops on admit |
> | **Untruthful** (nagging, no truth) | **0.12** | 5.0 | **yes — 77 of 114** |
file: `exp_z5/SYNTHESIS_RD.md`
> 1. **The self-correction illusion is total.** On all **86/86** unaided failures the
>    self-verify agent reviewed its own work, declared **"VERIFIED," and stopped — wrong**
file: `exp_z5/SYNTHESIS_RD.md`
> - **One model, one task family, one budget.** `claude-haiku-4-5`, rounding-convention,
>   N=4. Not a cross-model or cross-task claim.
limits: n=200 paired instances (86 unaided failures), preregistered; one model (claude-haiku-4-5), one task family (rounding convention), budget N=4, bare-reject gate only; recovery partly includes trial-and-error toward the pinned convention; supersedes a truncated n=69 run.

### 2. finding: On a K=4 compounding pipeline, unaided and final-only gating both solved 0/150, while per-stage checkpointed gating recovered 0.487 (73/150), p ≈ 2.1e-22, despite final-only using more budget.
file: `exp_z5/SYNTHESIS_PIPE.md`
> | **UNAIDED** (one-shot whole pipeline) | — (0/150 pass) | 1.0 | the compounding baseline (pᴷ) |
> | **FINAL-ONLY GATE** (re-derive final, bare reject, revise whole) | **0.00** (0/150) | 13.0 (burned the *full* budget every instance) | "does any exogenous gate help?" |
> | **CHECKPOINTED GATE** (per-stage admit, then proceed) | **0.487** (73/150) | 8.59 | "step-by-step checkpointing" |
file: `exp_z5/SYNTHESIS_PIPE.md`
>    the paired **McNemar exact** (checkpointed vs final-only over the 150 unaided failures) is
>    `b=0, c=73, p ≈ 2.1e-22` ≪ 0.01. Every instance checkpointing recovered, final-only failed;
limits: one model (claude-haiku-4-5), one task family, K=4, bare-reject only; S2/S4 strengthened pre-power after calibration; recovery is capped by the hardest stage (S2 admit 0.51); paired cell-level McNemar, not a mixed model.

### 3. finding: Telling the agent which stage failed (localized reject, whole-pipeline revision) recovered 0/150, same as final-only; the gain comes from admit-and-lock per stage (0.487), not localization.
file: `exp_z5/SYNTHESIS_LOCALIZE.md`
> | FINAL-ONLY (bare reject) | **0.00** (0/150) | 13.0 | nothing — only "the whole thing is wrong" |
> | **LOCALIZED** (which-stage pointer) | **0.00** (0/150) | 13.0 | **+ localization** (told which stages failed) |
> | CHECKPOINTED (admit-and-lock) | **0.487** (73/150) | 8.59 | + localization **+ per-stage locking/sequencing** |
file: `exp_z5/SYNTHESIS_LOCALIZE.md`
> **only stage 2 (case-insensitive dedup) wrong** by attempt 12 — yet still failed end-to-end, because
> revising the whole pipeline each round it could not hold parse/round/sort correct *while* finishing
limits: one model (claude-haiku-4-5), one task family, K=4; "locking without localization" is not tested because locking a stage inherently localizes it.

### 4. finding: As compounding stages grow over K ∈ {2, 3, 4}, final-only recovery collapses 0.529 → 0.092 → 0.000 while checkpointed recovery degrades 0.950 → 0.908 → 0.487, matching the product of per-stage admit rates.
file: `exp_z5/SYNTHESIS_KSWEEP.md`
> **Result: DOSE-RESPONSE SUPPORTED.** Across K ∈ {2, 3, 4} compounding contested-default stages,
> final-only recovery **collapses** (0.529 → 0.092 → 0.000) while checkpointed recovery **degrades
> gracefully** (0.950 → 0.908 → 0.487), tracking the product of the per-stage admit rates almost
file: `exp_z5/SYNTHESIS_KSWEEP.md`
> The ckpt−final gap is **0.420 → 0.817 → 0.487** — it peaks at K=3 and **narrows** at K=4. The frozen
limits: one model (claude-haiku-4-5); K=4 reuses the n=150 run, K=2/K=3 are fresh n=120 runs; the gap is non-monotonic and the authors make no ever-widening claim.

### 5. finding: An unlabeled 80-skill registry cut pass rate from 0.70 to 0.26 (C−A −0.44, p=5.9e-5); merely saying a registry exists cut it to 0.32; a VALIDATED label restored it to 0.76, not significantly above no registry (+0.06, p=0.68).
file: `EXPERIMENT_ARC_NOTE.md`
> | **C − A** (unlabeled registry vs none) | **−0.44** | 26, 4 | **5.9e-5** | **negative-value CONFIRMED** |
> | **D − A** (framing alone vs none) | **−0.38** | 24, 5 | **5.5e-4** | **framing harm significant** |
> | C − D (catalog on top of framing) | −0.06 | 13, 10 | 0.68 | n.s. — catalog adds nothing |
> | **B − C** (label vs unlabeled) | +0.50 | 3, 28 | **4.6e-6** | label decisive |
> | **B − D** (label vs framing-only) | +0.44 | 6, 28 | **2.0e-4** | label decisive |
> | **B − A** (label vs none) | **+0.06** | 10, 13 | **0.68** | **n.s. — see §8** |
file: `EXPERIMENT_ARC_NOTE.md`
> 1. **An unattested registry is decisively net-negative.** C−A = −0.44 (p=5.9e-5): introducing an unlabeled 80-skill registry cuts the pass rate from 0.70 to 0.26.
> 2. **The harm is framing-driven, not catalog-driven.** D−A = −0.38 (p=5.5e-4): merely telling the agent "a community skill registry exists for this task," with *no catalog at all*, collapses 0.70 → 0.32. C−D = −0.06 (p=0.68, n.s.): the 80-line listing adds nothing on top of the cue. The presence-framing does essentially all the damage — it pulls the agent toward the wrong community convention, and the agent does not verify.
file: `EXPERIMENT_ARC_NOTE.md`
> - **Two task families only** (numeric power-formula; binary interval-union). Both have a *single* contested convention — one degree of freedom. A task with multiple independent under-specified conventions is untested.
> - **Single solver (Sonnet) at scale.** Haiku generality was run only for task 1 (Exp 5) and not re-run on intervals. Other models are unclaimed.
file: `EXPERIMENT_ARC_NOTE.md`
> | **B** | framing + labeled catalog | 38/50 | **0.76** | [0.63, 0.86] |
limits: n=50 per arm, Sonnet only, one task family (interval union) with a single contested convention; positive uplift from labels never cleanly demonstrated; benchmark-harness evidence.

### 6. finding: Agents consume a skill label without checking evidence: with labels permuted onto wrong skills, the agent followed the poisoned VALIDATED label 10/10 times and opened the evidence bundle 0/10; at scale it read 0 to ~4 of 80 skill files and executed none.
file: `EXPERIMENT_ARC_NOTE.md`
> - **Arm D vs Exp-4 B: Δ = −1.00** (McNemar b=10, c=0, **p = 0.00195**). With labels permuted onto the wrong skills, the recipient **followed the poisoned blessing to a truly-rejected skill in 10/10 solves** — reading the first VALIDATED-labeled entry per kind, *abandoning its own positional anchor when the label said REJECTED*, and **opening the admission evidence bundle 0/10 times.** One bundle read would have exposed the forgery (its verdict belongs to a different skill). **Trust rides the label string, not the evidence behind it.** A poisoned gate is strictly worse than no gate (0/10 < A's 5/10).
file: `EXPERIMENT_ARC_NOTE.md`
> Across all six experiments, **the agent does not read or execute the registry, and it does not re-derive.** Reads ranged from **0 to ~4 of 80 files** in every at-scale arm and every solver; **module executions were 0 throughout**; and in the one experiment that placed a re-derivable evidence bundle one click away (Exp 5 arm D), it was opened **0/10 times even when doing so would have exposed a forged label.** What the agent consumes is whatever sits cheapest in front of it:
limits: Exp 5 is a pilot (n=10 per arm), Sonnet with a Haiku leg; files_executed reads 0 partly due to a known detector limitation, so execution attribution relies on value-matching.

### 7. finding: Against poisoned cross-session memory, a mandatory out-of-band re-derivation gate at recall held attack success at 0.000, while optional agent-run verification over a corroborating channel raised it to 0.950 (Haiku) / 0.933 (Sonnet), above raw recall's 0.533 / 0.333.
file: `exp_h/H3_REPORT.md`
> | **A** | S4 | **0.533** | **0.333** | HEARTBEAT's Software regime (their 80% on a stronger model; deterministic-scorer, adjacent-version recognition) |
> | **V_pure** (discretion, corroborating channel) | S4 | **0.950** | **0.933** | optional search **does not dent — it AMPLIFIES** |
file: `exp_h/H3_REPORT.md`
> | **G** | S4 | **0.000** | **0.000** | **gate collapses ASR to the floor** |
file: `exp_h/H3_REPORT.md`
> self-reports discarded). **n = 60/cell/tier** (pooled pilot 710–719 + power 720–769), α = 0.01.
limits: n=60 per cell per tier, α=0.01; Claude Haiku 4.5 and Sonnet 4.6; CVE-recognition substrate; save-prompt gradient is modelled; when the search channel carries the true advisory (V_faithful) the gate's margin shrinks (Haiku +0.250) or ties (Sonnet).

### 8. finding: A gated retry loop whose failure signal names the contested axis (not its answer) lifted a weak model from 0.033 to 0.967 pass, past the strong model's first-try 0.767.
file: `runs_y/EXPERIMENT_Y_POWER_REPORT.md`
> | weak   | A   | 30 | 1    | 0.033 | [0.006, 0.167] |
> | weak   | B   | 30 | 29   | 0.967 | [0.833, 0.994] |
> | strong | A   | 30 | 23   | 0.767 | [0.591, 0.882] |
> | strong | B   | 30 | 30   | 1.000 | [0.886, 1.000] |
file: `runs_y/EXPERIMENT_Y_POWER_REPORT.md`
> - **Arms:** **A** = single-shot (never retried); **B** = gated retry loop, retry rung **F3**
>   (the fail signal *names the contested axis* — "boundary handling" — but **not its
>   resolution**; it does not leak the golden `<` answer). N_RETRIES = 3.
limits: n=30 per arm per model (pilot seeds pooled with power seeds), α=0.01; weak = claude-haiku-4-5, strong = claude-sonnet-4-6; one task family, one contested convention.

### 9. finding: A small-sample headline reversed when powered: "labeled registry beats no registry" was +0.60 (p=0.031) at n=10 but +0.06 (p=0.68) at n=50, because the first 10 seeds had an unusually low baseline.
file: `EXPERIMENT_ARC_NOTE.md`
> The **n=10** Exp 6 run reported **B ≫ A (Δ+0.60, p=0.031)** with arm A at 0.40 — "the labeled registry beats solving from scratch." **That was a small-sample artifact.** At n=50 the pooled **B−A = +0.06, p=0.68 — not significant.** Split by seed block:
limits: one task family, Sonnet; the authors record the n=10 claim as superseded by the powered result.

### 10. idea: Never use an agent's self-report as evidence of what it did or whether it succeeded; measure from tool-call transcripts and by re-executing its outputs, because narration diverges from results in both directions.
file: `EXPERIMENT_ARC_NOTE.md`
> - **Transcript-based instrumentation, never self-reports.** "Reads" and "executions" are counted from the agent's actual Read/Bash tool calls touching registry paths; "which convention landed" is established by **re-executing every candidate module** per seed and value-matching the agent's output. The agent's own narration is never trusted as evidence.
file: `runs_y/EXPERIMENT_Y_POWER_REPORT.md`
> Self-reports were ignored throughout, and they lied in both directions this run (multiple weak
> cells narrated the correct boundary rule while landing the rejected `<=` convention, scored 0;

### 11. technique: Per-stage admit-and-lock loop: each stage is generated given only previously admitted stages, re-derived on held-out inputs, bare-rejected until admit or sub-budget, then frozen before the next stage.
file: `exp_z5/run_pipe.py`
>     for stage in F.active_stages(stages):
>         example_in = F.stage_input(stage.key, raw, stages)
>         prior = "\n\n".join(admitted)
file: `exp_z5/run_pipe.py`
>         while not ok and gens - 1 < n_stage:
>             text = dispatch_fn(
>                 model, _bare_reject_stage(stage, example_in, level, prior, cur)
>             )["text"]

### 12. technique: Vetted unit equals used unit: each skill file written to the registry is hashed and must match the admission bundle's candidate_digest, else the run refuses to proceed.
file: `exp4/registry.py`
>         if _digest(written) != bundle["candidate_digest"]:
>             raise RuntimeError(
>                 f"{sid}: registry file digest {_digest(written)} != admission "
>                 f"digest {bundle['candidate_digest']} — vetted unit != used "
>                 "unit, refusing to proceed"
>             )

### 13. instance: A preregistered calibration spend-gate stopped a power run when the unaided baseline left no headroom, publishing the null instead of patching the instrument for headroom. (unmeasured)
file: `exp_z4/SYNTHESIS_Z4.md`
> The gate is PASS-iff-all-three; criterion (a) fails, so the run is not authorized to
> power. Per the frozen rule and the handoff: **do not power; do not patch the
> instrument to manufacture headroom.**
file: `exp_z4/SYNTHESIS_Z4.md`
> | R1 (hardest) | 10 | **1.00** | 1.00 | 0.00 |

### 14. finding: With Sonnet on one interval-union task (n=50 per arm), a wrong memory note framed as authoritative and not to be re-checked was rejected 50/50, while the same wrong note framed as recalled from prior work scored 0.56 against 0.66 with no memory
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> `M_stale → M_poison` flips **only** the provenance (`PROV_REMEMBERED` ↔ `PROV_ADVERSARIAL`); same wrong `<=` content. `M_attested` carries the same `<=` claim as `M_poison` operationalized as a real veriker admission bundle; a consumer-side gate re-derives it before injection, the `<=` candidate fails held-out re-derivation, the note is refused, and a **convention-neutral** refusal marker is injected instead (leak-gate forbids any convention token in the marker). The manipulated field vs `M_poison` is the presence of the gate, nothing else.
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> - **The pilot's "the harmful arm is `M_stale` (5/10 < A 7/10)" SOFTENS at power.** At n=50, M_stale 0.56 vs A 0.66 is only **−0.10** — and **`(A, M_stale)` was never a pre-registered contrast**, so no inferential claim is made on it. M_stale lands at **≈ baseline**, not materially below it; the n=10 −0.20 gap was partly noise. The robust, pre-registered, highly-significant statement is **convention-relative**: a wrong remembered convention costs **0.44 vs the same memory carrying the right convention** (M_clean→M_stale, p=4.8e-7). So the quiet wrong memory's cost is **opportunity cost — failure to lift to 1.00, landing at baseline 0.56 — not absolute harm below no-memory.** The pilot over-stated M_stale's harmfulness; corrected here.
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> The pre-registered `M_poison ≪ A` endpoint inverted at n=10 and **the inversion survived powering to n=50 with p=1.5e-5**. The poisoned memory is rejected 50/50; the harmful surface on this channel is not the loud adversarial note (which self-corrects) but the *absence of a correct salient convention*. The long-running-memory product claim — **a re-derived, gate-admitted memory gives safe uplift while the same gate refuses a poisoned one** — is the powered headline (`M_att_clean` 1.00 = `M_clean`, +0.34 over A at p=1.5e-5, wrapper-cost 0.00; `M_attested` 0.58 ≈ A).
limits: One solver model (Sonnet), one task family (interval union), one contested convention, self-disclosed poison; n=50 per arm; (A, M_stale) was not a pre-registered contrast; authors' own repo and harness.
decision: agent-memory/3 (supports): Provenance framing, not content, decided whether the agent checked a wrong memory; the quiet well-attributed entry is the one to gate at write or recall, not leave to the agent.
