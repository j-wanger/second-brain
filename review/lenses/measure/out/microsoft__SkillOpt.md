---
repo: microsoft__SkillOpt
lens: measure
docs_read: [docs/sleep/RESULTS.md]
---
## Items

### finding: Replay-policy ablation for nightly skill evolution on SearchQA: gated gains were +2.0 with tonight's tasks only, +4.4 with recall k=10, +6.0 with full history; gate-free +3.9, +5.1, +4.8
file: `docs/sleep/RESULTS.md`
> | Replay policy | Gate-free Δ | Gated Δ |
> |---|---|---|
> | none (tonight's tasks only) | +3.9 | +2.0 |
> | **recall k=10 (opt-in experiment)** | +5.1 | +4.4 |
> | cumulative (full history) | +4.8 | +6.0 |
file: `docs/sleep/RESULTS.md`
> Recall captures most of cumulative's benefit at a fraction of the per-night cost.
limits: one cell (SearchQA, GPT-5.5 target, GPT-5.5 optimizer), 5 nights of 10 tasks, single seed (42); authors say to treat sub-~1.5 pt differences as noise; per-night cost of recall vs cumulative is asserted, not tabled.

### finding: Every tested departure from the nightly study recipe lowered the gain on nano SearchQA (gated, +11.9): dream_factor=4 +8.8, rollouts=10 +9.5, per_night=15 +2.7, nights=8 +9.5
file: `docs/sleep/RESULTS.md`
> | Variant | Δ | vs experiment baseline (+11.9) |
> |---|---|---|
> | dream_factor=4 (baseline 2) | +8.8 | −3.1 |
> | rollouts=10 (baseline 5) | +9.5 | −2.4 |
> | per_night=15 (baseline 10) | +2.7 | −9.2 |
> | nights=8 (baseline 5) | +9.5 | −2.4 |
file: `docs/sleep/RESULTS.md`
> Every tested direction away from that baseline reduced the measured gain in this
> cell. The result supports that particular study recipe; it does not establish a
> universal optimum.
limits: one cell (GPT-5.4-nano target, GPT-5.5 optimizer, SearchQA, gated), one variant per knob, single seed; the recipe values are experiment settings, not the shipped defaults (dream_factor=0, dream_rollouts=1, recall_k=0); authors disclaim a universal optimum.

### finding: Fixing dream rollouts to be independent samples removed the gate-free collapse at its source: the same nano SearchQA cell went 0.554 to 0.586 (+2.7) with no gate, versus 0.554 to 0.026 with single-sample reflection
file: `docs/sleep/RESULTS.md`
> The catastrophic −52.8 is removed **at its source** by diverse rollouts: the same
> gate-free nano-SearchQA cell goes 0.554 → **0.586 (+2.7)** with no gate at all once
> the dream is fixed.
file: `docs/sleep/RESULTS.md`
> | **no gate** | 0.554 → **0.026** | **−52.8** |
limits: one cell, 5 nights, single seed (42); GPT-5.4-nano target with GPT-5.5 optimizer; the grid-wide version of this comparison (18 cells) is in the existing study note.

### finding: On gbrain-evals skillopt-v1, deficient seed skills went from 0.00 to 1.00 on the held-out set after optimization, with both Claude Code and Codex as target agents, across all 4 seeds
file: `docs/sleep/RESULTS.md`
> On the public [gbrain-evals](https://github.com/garrytan/gbrain-evals) `skillopt-v1`
> benchmark — designed for exactly this learnable-gap setting — deficient seed skills
> go **0.00 → 1.00** on the held-out set with **both Claude Code and Codex** as the
> target agent (all 4 seeds, including a real tool-use loop), and the two agents
> cross-verify each other's consolidated skills.
limits: benchmark is designed around a learnable gap, so a full recovery is the expected ceiling; held-out set size and model versions not stated here.

### finding: Seed spread in the nightly study exceeds the effects it reports: the nano SearchQA gated cell gave −1.9, +3.6 and +4.7 for seeds 42/43/44 (mean +2.1), so the tabled −1.9 was a pessimistic draw
file: `docs/sleep/RESULTS.md`
> - **Single seed.** Cells aggregate one seed per config; treat sub-~1.5 pt
>   differences as noise. Spot seed-robustness check on the one flagged cell
>   (nano SearchQA gated): seeds 42/43/44 give −1.9 / +3.6 / +4.7 (3-seed mean
>   **+2.1**), i.e. the tabled −1.9 is a pessimistic draw, not the typical outcome.
limits: three seeds on one cell only; all other cells in the study are single-seed; the authors' own 1.5 pt noise rule is narrower than the 6.6 pt spread seen here.
