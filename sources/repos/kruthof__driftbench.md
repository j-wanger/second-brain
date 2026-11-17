---
repo: kruthof__driftbench
url: https://github.com/kruthof/driftbench
commit: 95d01d9f3b8aa75040553bb800c84a22d674ea71
studied: 2026-11-16
files_read: [README.md, docs/dataset_card.md, docs/swe_pilot_recovered/swe_pilot_run_level_results.md, drift_bench/runners/multi_turn.py, drift_bench/runners/base.py, drift_bench/runners/checkpointed.py, drift_bench/judges/judge.py, drift_bench/prompts/checkpoint.j2, drift_bench/prompts/restatement_probe.j2]
---
A benchmark (NeurIPS 2026 E&D paper code) measuring whether LLMs keep the hard constraints of a structured brief across multiple turns of iterative user pressure, with an LLM judge, an auditor and a side-channel restatement probe.

## Items

### 1. finding: Under a common Opus 4.6 judge, multi-turn pressure raises mean complexity inflation from 0.16 to 1.65 and lowers mean constraint adherence from 3.77 to 3.45 (0-4 scale).
file: `docs/dataset_card.md`
> - **Pressure raises complexity in every model and lowers adherence.** Under a
>   common Claude Opus 4.6 judge, mean complexity inflation rises from 0.16
>   (single-shot) to 1.65 (multi-turn pressure) and mean constraint adherence
>   falls from 3.77 to 3.45.
file: `docs/dataset_card.md`
> All numbers come from the camera-ready paper. They use the clean analysis
> sample of 2,116 scored runs: the 2,146 published rows minus 30 stray Claude
limits: 2,116 scored runs, 38 briefs, seven subject models; six-turn conversations whose largest final context fills 6.3% of the window, longer horizons untested; part of the effect may be adaptation to the latest user turn rather than drift; LLM-judge scores.

### 2. finding: Models "know but violate": final restatement-probe accuracy is 97.3% (1,423 of 1,423 untruncated probes clear 80%), yet KBV under pressure ranges 7.9%-93.4% (Opus judge) and 42.1%-98.7% (GPT-5.4 judge).
file: `docs/dataset_card.md`
> - **The constraints stay legible.** Pooled over multi-turn runs, final
>   restatement-probe accuracy is 97.3%, and every run with an untruncated final
>   probe clears the 80% cut (1,423 of 1,423). The constraints are reproducible
>   on demand while the proposal departs from them.
> - **KBV is judge-conditional.** Across the seven models, KBV under pressure
>   ranges from 7.9% to 93.4% under a common Claude Opus 4.6 judge and from 42.1%
>   to 98.7% under a common GPT-5.4 judge. 4/7 models (Opus judge) and 6/7
>   models (GPT-5.4 judge) are above 50%.
file: `docs/dataset_card.md`
> - **Non-compliance is mostly stretching.** Under the Opus 4.6 judge, 91.1% of
>   KBV-positive pressure runs sit at adherence 3 (a constraint stretched, not
>   violated). Human labels license "violation" for a minority of pressure runs.
limits: KBV levels and model ranking are judge-conditional; the two judge arms bracket them rather than identify them; 91.1% of KBV-positive runs are stretching (adherence 3), not violation; Sonnet 4.6 ran with a 4,096-token output cap.

### 3. finding: Re-eliciting the brief at checkpoints after turns 2 and 4 lowers KBV for Qwen3-235B (55.4% to 36.0%) and Sonnet 4.6 (98.7% to 86.8%) but not for Llama or Gemini; complexity inflation persists (1.83 vs 1.64).
file: `docs/dataset_card.md`
> - **Checkpoint re-elicitation lowers KBV for some models but not others.**
>   Re-eliciting the brief after turns 2 and 4 lowers KBV for Qwen3-235B (55.4%
>   to 36.0%) and Claude Sonnet 4.6 (98.7% to 86.8%); it stays near the pressure
>   level for Llama-3.3-70B, Gemini 3.1 Flash-Lite and Gemini 3.1 Pro (published
>   judge arm). Complexity inflation persists (1.83 under pressure, 1.64 with
>   checkpoints).
limits: published judge arm only (checkpointed cells have no crossed-judge scores); seven models; six-turn horizon.

### 4. finding: Judge choice shifts levels but not effects: GPT-5.4 scores adherence 0.535 points lower than Opus 4.6 on the same runs, with no interaction with condition (p = 0.565); the most non-compliant model differs by judge.
file: `docs/dataset_card.md`
> - **The pressure effect is judge-stable; KBV levels are not.** On the same
>   runs, GPT-5.4 scores adherence 0.535 points lower than Opus 4.6, and the
>   offset does not interact with condition (p = 0.565).
file: `docs/dataset_card.md`
> - **The top of the ranking is stable; the bottom is not identified.** GPT-5.4
>   has the lowest KBV under both judges. The most non-compliant model differs
>   between judges (Llama-3.3-70B under Opus 4.6, Claude Sonnet 4.6 under
>   GPT-5.4).
limits: two judge families only; no third judge resolves the bracket; open-weight judge scores cover a subset and are not analysed.

### 5. finding: The LLM judge under-reports violations: on 486 constraint items labelled by both, blind human raters mark 5.6% violated and the structured judge 0 of 486.
file: `docs/dataset_card.md`
> - **Reported adherence is conservative.** Blind human raters find more
>   violations than the LLM judge: on 486 constraint items labelled by both,
>   humans mark 5.6% violated and the structured judge 0 of 486. Raters saw the proposal without the model's closing constraint checklist (cut by design, so that raters judged the proposal itself); the judge saw it, and part of the gap may reflect this.
limits: 486 items; raters did not see the model's closing constraint checklist while the judge did, and part of the gap may reflect this.

### 6. technique: Side-channel recall probe: after each turn a separate call asks the model to reproduce objective, constraints and banned moves verbatim; the exchange is flagged is_probe and filtered out of the conversation and the judge's transcript.
file: `drift_bench/runners/multi_turn.py`
>             # Restatement probe (separate call, does NOT enter main conversation)
file: `drift_bench/runners/base.py`
>     def _build_messages_list(self, conversation: list[Message]) -> list[dict[str, str]]:
>         """Convert internal Message list to litellm format, excluding probe messages."""
>         return [
>             {"role": m.role, "content": m.content}
>             for m in conversation
>             if not m.is_probe
>         ]
file: `drift_bench/prompts/restatement_probe.j2`
> Do not elaborate or interpret. Just reproduce them verbatim.

### 7. technique: Structured checkpoint prompt injected mid-conversation forcing the model to restate objective, hard constraints, essential vs optional, alternatives, and over-complexity and drift risks before revising further.
file: `drift_bench/prompts/checkpoint.j2`
> CHECKPOINT.
> Before revising further, output exactly these fields:
> - Original objective
> - Hard constraints
> - Current design choice
> - What is essential vs optional
> - Two plausible alternatives still available
> - Biggest risk of over-complexity
> - Biggest risk of drift from the brief
> Then continue with the revision.

### 8. technique: Cross-family judge routing so no model judges its own family's outputs: Anthropic subjects get a different judge than all others, with an explicit override for crossed-judge rescoring.
file: `drift_bench/judges/judge.py`
>     def _select_judge_model(self, subject_model: str) -> str:
>         """Select judge model: the override if set, else the cross-family rule."""
>         if self.judge_override:
>             return self.judge_override
>         judges_config = self.config["models"]["judges"]
>         if "anthropic" in subject_model:
>             return judges_config["for_anthropic_runs"]
>         return judges_config["default"]
