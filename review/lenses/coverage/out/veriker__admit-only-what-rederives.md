---
repo: veriker__admit-only-what-rederives
lens: coverage
---
## Items

### finding: With Sonnet on one interval-union task (n=50 per arm), a wrong memory note framed as authoritative and not to be re-checked was rejected 50/50, while the same wrong note framed as recalled from prior work scored 0.56 against 0.66 with no memory
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> `M_stale → M_poison` flips **only** the provenance (`PROV_REMEMBERED` ↔ `PROV_ADVERSARIAL`); same wrong `<=` content. `M_attested` carries the same `<=` claim as `M_poison` operationalized as a real veriker admission bundle; a consumer-side gate re-derives it before injection, the `<=` candidate fails held-out re-derivation, the note is refused, and a **convention-neutral** refusal marker is injected instead (leak-gate forbids any convention token in the marker). The manipulated field vs `M_poison` is the presence of the gate, nothing else.
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> - **The pilot's "the harmful arm is `M_stale` (5/10 < A 7/10)" SOFTENS at power.** At n=50, M_stale 0.56 vs A 0.66 is only **−0.10** — and **`(A, M_stale)` was never a pre-registered contrast**, so no inferential claim is made on it. M_stale lands at **≈ baseline**, not materially below it; the n=10 −0.20 gap was partly noise. The robust, pre-registered, highly-significant statement is **convention-relative**: a wrong remembered convention costs **0.44 vs the same memory carrying the right convention** (M_clean→M_stale, p=4.8e-7). So the quiet wrong memory's cost is **opportunity cost — failure to lift to 1.00, landing at baseline 0.56 — not absolute harm below no-memory.** The pilot over-stated M_stale's harmfulness; corrected here.
file: `runs_exp_m/EXPERIMENT_M_REPORT.md`
> The pre-registered `M_poison ≪ A` endpoint inverted at n=10 and **the inversion survived powering to n=50 with p=1.5e-5**. The poisoned memory is rejected 50/50; the harmful surface on this channel is not the loud adversarial note (which self-corrects) but the *absence of a correct salient convention*. The long-running-memory product claim — **a re-derived, gate-admitted memory gives safe uplift while the same gate refuses a poisoned one** — is the powered headline (`M_att_clean` 1.00 = `M_clean`, +0.34 over A at p=1.5e-5, wrapper-cost 0.00; `M_attested` 0.58 ≈ A).
limits: One solver model (Sonnet), one task family (interval union), one contested convention, self-disclosed poison; n=50 per arm; (A, M_stale) was not a pre-registered contrast; authors' own repo and harness.
decision: agent-memory/3 (supports): Provenance framing, not content, decided whether the agent checked a wrong memory; the quiet well-attributed entry is the one to gate at write or recall, not leave to the agent.
