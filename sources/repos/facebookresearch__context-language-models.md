---
repo: facebookresearch__context-language-models
url: https://github.com/facebookresearch/context-language-models
commit: 483198229ab7b90c0eed4651306ab3b3505aaf50
studied: 2026-11-16
files_read: [README.md, clm/clm_harness/README.md, clm/clm_harness/clm_agent/prompts.yaml, clm/clm_harness/context_env/edit_gate.py, clm/clm_harness/utils/budget.py, clm/clm_icl/README.md, clm/clm_icl/proposer_prompt.md, clm/clm_icl/evolve.py, clm/clm_icl/note.py, clm/clm_icl/propose.py, clm/clm_rl/README.md, clm/clm_rl/patches/0001-slime_bridge-dual-channel-advantage.patch, clm/clm_contextbench/README.md, suffix_cache_reuse/README.md, suffix_cache_reuse/vllm/README.md]
---
Research code for "Context Language Models": an agent harness in which the model manages its own context by editing a file that mirrors its conversation, plus skill evolution (in-context learning) and an RL advantage for context-management turns, and a KV-cache serving extension (Suffix Cache Reuse) that makes mid-context edits cheap to serve.

## Items

### 1. technique: Context as an editable file: the harness mirrors every turn after system prompt and task to a file with numbered turn headers; the model compacts with ordinary shell edits and the harness parses the file back, keeping system prompt and task pinned.
file: `clm/clm_harness/README.md`
> 1. **Mirror.** Before each command, the harness writes the model's editable context to
>    `/tmp/.live_ctx/LIVE_CTX_MAIN.txt` in the sandbox. This is every turn after the system
>    prompt and the task, one `[[CTX_TURN i role=…]]` block per message.
file: `clm/clm_harness/README.md`
> 4. **Read back.** If the file changed, the harness parses it back into a valid message list.
>    The system prompt and the task stay pinned. The edit gate decides whether to accept the
>    edit, and the model gets a one-line receipt. A turn that only edits the mirror and prints
>    nothing does not count as a task step.
file: `clm/clm_harness/clm_agent/prompts.yaml`
> **Locate text with code — never paste or retype it** (context is long: retyping wastes
>   tokens and usually mis-matches).

### 2. finding: Zero-shot CLMs beat SOTA context-management strategies: 11.4% higher accuracy with 21.5% fewer FLOPs on BrowseComp-Plus, 5% higher with 59% fewer FLOPs on 12-hour EdgeBench, 65% greater improvement at equal compute on a 24-hour agent-swarm task.
file: `README.md`
> - **Zero-shot.** Building CLMs zero-shot with existing models outperforms SOTA
>   context-management strategies across a variety of tasks: 11.4% higher accuracy with 21.5%
>   fewer FLOPs on BrowseComp-Plus, 5% higher scores with 59% fewer FLOPs on 12-hour EdgeBench,
>   and 65% greater improvement with the same compute on a 24-hour multi-repository agent-swarm
>   task.
limits: README summary of the paper; baselines, models, seeds and trial counts not stated in the repo.

### 3. idea: Under prefix caching, a context edit forces re-reading of everything after it, so compaction should be batched and placed where little useful tail follows; a detailed summary costs little since the tail is re-read anyway.
file: `clm/clm_harness/clm_agent/prompts.yaml`
> **Compact cheaply** — an edit forces everything *after* it to be re-read, so cost grows
>   with how much text FOLLOWS the edit:
>   - **Batch**: one large compaction beats many small edits.
file: `clm/clm_harness/clm_agent/prompts.yaml`
>   - **Be generous in the summary**: the tail is re-read regardless, so a detailed
>     replacement is essentially free.

### 4. technique: Edit gate on self-edits: "fit" accepts an edit if the context still fits the limit, "shrink" only if it got smaller; a rejected edit is not applied and the model gets a fixed note explaining why.
file: `clm/clm_harness/context_env/edit_gate.py`
> def may_grow(*, allow_growth: bool, limit: int, after: int) -> bool:
>     """Growth is allowed under the fit gate when the result still fits.
file: `clm/clm_harness/context_env/edit_gate.py`
>         f"\n[LIVE_CTX_MAIN.txt: edit REJECTED — it GREW context "
>         f"~{baseline}->{after} tokens, so it was NOT applied (still ~{before}). "
>         f"{rule}: you likely duplicated/appended "
>         f"content — replace stale text with a SHORTER summary instead.]"

### 5. technique: Adaptive urgent compaction nudge: fires when headroom falls below max(10% of the limit, 2 x largest of the last 3 tool outputs), capped at half the limit, so one large output cannot jump past a fixed 90% threshold.
file: `clm/clm_harness/utils/budget.py`
>         need = max(10% of the limit, c x the largest of the last 3 tool outputs), capped at
>         half the limit. A fixed band misses whenever one output is wider than the band (the
>         context jumps from below it straight past the limit); sizing it from the outputs
>         fires the nudge while there is still room for the next one. When outputs are small
>         this is exactly the 90% rule.
file: `clm/clm_harness/utils/budget.py`
>         persistent_nudge_obs_mult: float = 2.0,
file: `clm/clm_harness/utils/budget.py`
>     #: The adaptive band never reaches below this fraction of the limit.
>     ADAPTIVE_FLOOR = 0.5

### 6. technique: Overflow handling by rollback, not truncation: drop the newest turns until a margin is free, demand a compaction, list the commands whose output overflowed; widen the margin after 3 ignored rollbacks to avoid livelock.
file: `clm/clm_harness/utils/budget.py`
>   * Optional ROLL BACK AND RETRY (``max_num_retry_on_limit`` > 0): on overflow, drop the
>     newest turns until there is room to compact in, then demand a compaction — repeatedly
>     — instead of ending the run.
file: `clm/clm_harness/utils/budget.py`
>                 "\nThese commands already ran and their output is what blew your budget, so their "
>                 "turns were discarded. Re-running them will just lose the context again — if you "
>                 "need one, make it print far less (head/grep/count instead of dumping):\n"
file: `clm/clm_harness/utils/budget.py`
> _ROLLBACK_ESCALATE_AFTER = 3

### 7. technique: Tool outputs over observation_max_chars are cut to the first 5000 and last 5000 characters with a hint to rerun a narrower command.
file: `clm/clm_harness/clm_agent/prompts.yaml`
> observation:
>   head_chars: 5000
>   tail_chars: 5000
>   too_long_hint: |
>     The output of your last command was too long. Try a command that produces
>     less output (head/tail/sed for fewer lines, a more selective grep/find, or
>     redirect to a file and search it).

### 8. technique: Skill evolution with a statistical gate: contrastive notes (same task success vs failure, or two successes one cheaper) feed a proposer; a candidate replaces the incumbent only if d > SE, or ties within 1 SE and is cheaper.
file: `clm/clm_icl/note.py`
>     1. ``reward``: two runs of the same task with different rewards;
>     2. ``reward, across tasks``: the worst and best remaining runs of different tasks;
>     3. ``cost``: two successful runs (reward > 0) of the same task with the same reward,
>        the better one cheaper (this is what remains once every run succeeds).
file: `clm/clm_icl/evolve.py`
>     - d > SE: pass (higher accuracy);
>     - d < -SE: fail (lower accuracy);
>     - otherwise a tie: pass only if the candidate's mean cost is lower, in the same metric.
file: `clm/clm_icl/README.md`
> Without `--dev-tasks`, selection uses the training tasks, which the proposer has seen;
> the run prints a warning and records `dev_equals_train: true` in `state.json`.

### 9. technique: Proposer must ground every lever in a cited episode and step ("cite the step or drop the lever"); candidate skills whose description cites no episode or step are dropped, not repaired.
file: `clm/clm_icl/proposer_prompt.md`
> re-deriving each failure from the rollout AT A STEP INDEX. If a lever's rationale cannot cite
> a concrete step in the evidence, DISCARD that lever; do not optimize a fiction. "Cite the
> step or drop the lever."
file: `clm/clm_icl/propose.py`
> CITE_RE = re.compile(r"\bE\d+\b|\bstep\s*\d+|\bmsg\s*\d+", re.I)

### 10. finding: Evolving the context-management skill text through this loop improved held-out accuracy by up to 35.9 points on a context-management task while reducing compute.
file: `README.md`
> - **In-context learning.** We show that CLMs can be steered with natural-language
>   instructions evolved through a standard skill-optimization loop, improving held-out
>   accuracy by up to 35.9 points on a context-management task while reducing compute.
limits: "up to" figure from README summary; task, models and seeds not stated in the repo.

### 11. technique: Dual-channel RL advantage: standard GRPO task reward on all tokens plus an efficiency term (clipped relative FLOPs saving vs successful siblings, weight 0.25) applied only to tokens of context-edit turns.
file: `clm/clm_rl/README.md`
> A[i, t] = r_i + w_eff * a_eff_i * m_i[t]
file: `clm/clm_rl/README.md`
> - `w_eff`: weight of the efficiency channel (0.25 in our runs).
file: `clm/clm_rl/patches/0001-slime_bridge-dual-channel-advantage.patch`
> +  ``a_eff = clip((mean_flops - flops) / mean_flops, -1, 1)``; all other trajectories

### 12. finding: Online RL with the dual-channel advantage improved Qwen3.5-9B on BrowseComp-Plus by 47.6% while using 12% fewer FLOPs.
file: `README.md`
> - **Reinforcement learning.** We also introduce an online reinforcement learning method for
>   CLMs, improving Qwen3.5-9B performance on BrowseComp-Plus by 47.6% while using 12% fewer
>   FLOPs.
file: `clm/clm_rl/README.md`
> | training data | OpenResearcher `rl` split (3,040 prompts), one epoch |
limits: one base model (Qwen3.5-9B); one epoch on 3,040 prompts; seeds not stated.

### 13. technique: Suffix Cache Reuse: diff each prompt against the session's previous one, relocate up to K=6 largest surviving spans by re-rotating cached keys' RoPE to new positions, prefill only new text; also applied when chat templates strip earlier reasoning.
file: `suffix_cache_reuse/README.md`
> diffs it against the session's previous prompt to find the spans that survived the edit, and
> relocates up to K of them, largest first (K=6 by default). For each relocated span such as C,
> it reuses the cached keys and values, re-rotates the keys' rotary position encodings to their
> new positions, and splices them in after B′. Only B′ and newly appended tokens are prefilled.

### 14. finding: SCR matched standard SGLang at 65.5% of its prefix-reuse FLOPs on BrowseComp-Plus (accuracy 60.6% vs 59.0%); on vLLM over 830 questions it cut FLOPs 24.7% and time 12.5% (58.88% vs 58.80%); reasoning stripping gave 5.4 of the 7.8 points reused.
file: `suffix_cache_reuse/README.md`
> SCR effectively reduces cache re-prefilling, matching the standard SGLang serving with
> 65.5% of its empirical prefix-reuse FLOPs on BrowseComp-Plus (BCP), averaged over three seeds
> (accuracy 60.6% with SCR and 59.0% with standard serving).
file: `suffix_cache_reuse/README.md`
> SCR for vLLM 0.19.1 shows the same pattern on all 830 BCP questions with Qwen3.6-27B over three
> seeds: it lowers prefix-reuse FLOPs per question by 24.7% and the time per question by 12.5%,
> with accuracy on par with standard vLLM serving (58.88% with SCR and 58.80% with standard
> serving).
file: `suffix_cache_reuse/README.md`
> context edit and reuses the cached states of the preserved text. On BCP, of the 7.8% of all
> prompt tokens reused by SCR beyond prefix-cache hits, 5.4 points come from reasoning
> stripping and 2.4 from other context edits.
limits: three seeds; Qwen3.6-27B only; vLLM paired difference +0.08 ± 0.82 points (SE over questions); K sweep on 64 questions; at concurrency 32 SCR lowered throughput (Qwen3.6-27B 1.34 vs 0.92 req/s).
