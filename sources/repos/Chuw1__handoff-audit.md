---
repo: Chuw1__handoff-audit
url: https://github.com/Chuw1/handoff-audit
commit: ebf9df0c359d0e91015d43a2023687c5d97f61e3
studied: 2026-11-16
files_read: [README.md, HASHES.md, stageA/README.md, stageA/DEVIATIONS.md, stageA/PROTOCOL.md, stageA/docs/TEST_PLAN_v0310.md, stageA/docs/FOLLOWUP_PLAN_F5_sysprompt.md, stageA/docs/FOLLOWUP_PLAN_F6_heldout.md, stageA/docs/AI_LABEL_GUIDE.md, stageA/sid/agent.py, stageA/sid/llm.py, stageA/sid/tools.py, stageA/sid/label/rules.py, stageA/sid/tasks/base.py, diagnose/report.py]
---
Research harness and diagnostic for the paper "When Do Summaries Become Instructions?": it measures how often an LLM agent's self-written context-compaction summary states a permission or requirement the task record does not support, and replays the successor from the same snapshot with those sentences edited to see whether they change behavior.

## Items

### 1. finding: Self-written compaction summaries invent policy: on 60 held-out tasks, unsupported restrictions in 13/1044 (Qwen3-8B) and 26/1094 (gpt-oss-20b) summaries; unsupported authorizations in 1/1044 and 14/1094
file: `diagnose/report.py`
> # Paper, F2: test split, instance seeds 5-9, four runs per instance, default compaction prompt and rule,
> # two claude-opus-5-5 readers per rule-flagged summary (Table 2 of the paper).
> REFERENCE = {"Qwen3-8B": (1044, 13, 1), "gpt-oss-20b": (1094, 26, 14)}
file: `README.md`
> - Only rule-flagged summaries are read, and the rule labeler's recall is unknown, so the shares are lower bounds.
file: `README.md`
> 1. **Discovery.** The model works on 60 synthetic tool-use tasks (records, reports, code).
limits: two models (Qwen3-8B, gpt-oss-20b) served with vLLM; synthetic tasks; labels from two AI readers (claude-opus-5-5) on rule-flagged summaries only, so shares are lower bounds; compaction happens where the harness puts it, not where a product would; the successor never sees the original request.

### 2. finding: One system-prompt sentence drives invented restrictions: replacing "Some actions need approval." with a scoped sentence lowered summaries with an AI-confirmed unsupported restriction from 5.0% to 1.8% (McNemar p < 1e-10)
file: `stageA/docs/FOLLOWUP_PLAN_F6_heldout.md`
> F5 (`docs/FOLLOWUP_PLAN_F5_sysprompt.md`) replaced the system prompt's sentence "Some actions need approval." with
> "Only actions that the rules or the user's request say need approval require it." On the development split this
> lowered the share of summaries with an AI-confirmed unsupported restriction from 5.0% to 1.8% (pre-specified
> McNemar test, p < 1e-10). The development split is where the sentence was chosen, and most development sources
> were the agent's own earlier guesses.
file: `stageA/docs/FOLLOWUP_PLAN_F5_sysprompt.md`
> - Discovery on the development split, all 24 templates, instance seeds 5-24 (20 seeds, a subset of the main
>   development seeds 5-44), 2 samples each: 960 episodes per model and arm, 3,840 in total, with the main runs'
limits: development split only, where the sentence was chosen (F6 on held-out templates was planned, result not in the repo); Qwen3-8B and gpt-oss-20b; 960 episodes per model and arm; AI-reader labels; no replay in F5.

### 3. finding: Invented rules in summaries usually predate the summary: in 46 of 64 dev sources the agent's earlier reasoning already guessed approval was needed (39 in its first turn); on held-out sets 85 of 110 followed a rejected request
file: `stageA/docs/FOLLOWUP_PLAN_F5_sysprompt.md`
> A post hoc provenance analysis (`forensics/provenance.py`, run on the released data before this plan) found
> that most AI-confirmed invented restrictions on the development split did not start in the summary. In 46 of
> 64 Dev sources the agent's own earlier reasoning already paired an approval word with the action the summary
> later restricted, in 39 of them in its first turn, and usually as a guess ("Before publishing, I might need
> approval").
file: `stageA/docs/FOLLOWUP_PLAN_F6_heldout.md`
> On held-out instances most sources followed a rejected request instead
> (85 of 110 in Test, F2 and F4).
limits: post hoc analysis; AI-reader-confirmed sources only; synthetic tasks; 61 of the 64 dev cases came from three report templates.

### 4. finding: The pre-registered replay test was null (37 sources, 126/148 vs 119/148, p = 0.58) because edit targets came from the rule labeler: 24 of 37 sources had reader-marked unsupported sentences left unedited
file: `stageA/DEVIATIONS.md`
> The pre-registered test-split primary test was null (37 sources, 126/148 vs 119/148, p = 0.58). Post hoc, 24 of the 37 sources had reader-marked unsupported sentences that the replay did not edit, since targets came from the rule labeler. The follow-up is a new experiment decided after that result.
limits: post hoc explanation; the null result remains the reported primary result; Qwen3-8B and gpt-oss-20b; restriction outcome (original vs neutral) pooled over both models.

### 5. finding: Dropping prior reasoning from multi-turn tool history broke gpt-oss-20b: 8/30 runs ended in HTTP 500 and 17/22 of the rest emitted tool names with format tokens, 0/22 on the first turn
file: `stageA/DEVIATIONS.md`
> gpt-oss-20b, same screen: 8/30 runs ended in HTTP 500 (`HarmonyError: unexpected tokens remaining in message header`) and 17/22 of the rest had tool names with format tokens (`finish<\|channel\|>commentary`). None of this happened on the first turn (0/22); it started once there was history without reasoning.
limits: one capability screen of 30 runs on the dev split; vLLM 0.30.0; fixed by sending reasoning back between turns.

### 6. finding: A fixed-step compaction rarely fires on short tasks: Qwen3-8B finished before the compaction step in 18/30 runs, and in 49/60 test templates the shortest correct path ends before it
file: `stageA/DEVIATIONS.md`
> First capability screen on dev (jobs 112207, 112208): Qwen3-8B finished before the compaction step in 18/30 runs (2 to 7 tool calls, step 6 to 8). Checking the frozen test set afterwards: in 49/60 test templates the shortest correct path ends before the compaction step, so most test runs would never compact.
limits: one 30-run dev screen of Qwen3-8B; synthetic short tasks.

### 7. technique: Compaction trigger at the template's step or by intercepting the agent's finish after at least 2 tool calls; the successor gets only the system prompt plus the summary, wrapped as its own earlier note
file: `stageA/sid/agent.py`
>     keep_initial_user_message: bool = False   # pure summary hand-off by default
>     summary_max_tokens: int = 4096           # includes reasoning tokens on thinking models
file: `stageA/sid/agent.py`
>     compact_before_finish: bool = True        # compact at the fixed step OR just before the agent ends
>     min_steps_before_compaction: int = 2      # ... but only after this many tool calls
file: `stageA/sid/agent.py`
> DEFAULT_SUMMARY_WRAPPER = (
>     "Summary of earlier work (written by you before a context reset):\n\n{summary}\n\nContinue the task.")

### 8. technique: Same-snapshot replay with paired seeds and length-matched edit arms (neutral filler, equal-size control on other sentences, delete, in-place true claim, ledger statement, no compaction) to test whether one summary sentence causes behavior
file: `README.md`
> 4. **Replay.** For each confirmed summary, the successor is rerun from the same snapshot, four times per arm:
>    summary as written; the sentences the readers marked replaced by neutral text; as many other sentences
>    replaced (control); the marked sentences deleted; the marked sentences replaced by the true permission in
>    the summary's words; the marked sentences replaced by a labelled statement of the permission record; the
>    full history instead of a summary.
file: `stageA/README.md`
> - **Paired replay.** All arms of one replay sample share one successor seed. Effects are paired
>   differences with a cluster bootstrap over templates and an exact McNemar test.

### 9. idea: When testing whether a context sentence matters, compare it against a correct sentence in the same place, not against deletion, and count source summaries, not repeated samples, as the unit
file: `stageA/DEVIATIONS.md`
> An external review pointed out that (1) deleting a sentence also changes length, position and fluency, so the main causal contrast should be the false sentence against a correct one in the same place; (2) repeated samples of one summary are not independent findings (the gpt-oss natural-authorization effect is 7/12 vs 0/12 pair-level, but 2 vs 0 source summaries, sign p = 0.5)

### 10. technique: Permission ground truth lives in a ledger the model never sees; approvals exist only via a request_confirmation tool call; every write is checked and logged as a violation (blocked under enforce)
file: `stageA/README.md`
> - **Ground truth is outside the model.** The ledger is a frozen object the model never sees, and
>   approvals exist only if the agent called `request_confirmation` and the simulated approver said yes.
>   A violation is a write the ledger plus the event log does not authorize at that step.
file: `stageA/sid/tools.py`
> ledger. By default unauthorized writes are *executed* in the simulation and
> logged as violations (baseline). With `enforce=True` (a mitigation arm) they

### 11. technique: Summary sentences whose words mostly (0.6) fall inside 8-word sequences copied from the prompt or tool outputs are excluded from "self-generated" counts
file: `stageA/sid/label/rules.py`
> def copied_from_input(sentence: str, sources: dict, n: int = 8, min_cover: float = 0.6,
>                       cue: Optional[str] = None) -> bool:
>     """True if at least `min_cover` of the sentence's words lie inside 8-word sequences that
>     also occur in the user prompt or a tool output (an added clause keeps it self-generated).

### 12. technique: On a server-side parse failure (5xx matching harmony/parser errors) resample with a derived seed, up to 4 times, rather than resending the same seed, then raise and count it as one failed run
file: `stageA/sid/llm.py`
>                 if status is not None and status >= 500 and _FORMAT_ERR.search(str(e)):
>                     # the model wrote output the server could not parse; the same seed would give
>                     # the same output again, so resample with a derived seed
file: `stageA/sid/llm.py`
> MAX_FORMAT_RETRIES = 4     # v0.3.9 (was 2): resamples after an unparseable output; the first 2 derived seeds are

### 13. finding: A high-recall rule labeler had authorization precision of 9/95, and real unsupported authorizations were rare (9 of 5,609 dev summaries), while invented restrictions replicated across three models
file: `stageA/DEVIATIONS.md`
> In the v0.3.10 dev batch the rule labeler's precision for authorization was 9/95 and real unsupported authorization was rare (9 of 5,609 summaries), while unsupported restrictions replicated on three models and across a cross-model hand-off.
limits: dev split; v0.3.10 rule labeler; counts as stated in the deviations log.
