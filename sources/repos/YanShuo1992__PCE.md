---
repo: YanShuo1992__PCE
url: https://github.com/YanShuo1992/PCE
commit: afe623953f8b1d66336c53502096288fe0e0efb9
studied: 2026-11-16
files_read: [README.md, exp/distill.yaml, group_distill.py, harness_def.py, net_policy.py, GEA_outer.py, self_improve_step.py, prompts/self_improvement_prompt.py, llm_withtools.py]
---
Population-Centered Evolution (PCE): a self-improving coding-agent loop (built on GEA and the Darwin Gödel Machine) that evolves the agent's harness with a fixed model, adding a "distill" agent that reads every population member's rollout on one instance and hands a summary block to the step that writes the next harness change. No measured results are in the repo.

## Items

### 1. technique: Before a parent's harness is improved, a distill agent reads all population members' rollouts on the same instance, contrasts solved against failed, and returns one harness-level "evolution point" as JSON, which is prepended to the diagnose prompt.
file: `group_distill.py`
> If ANY member solved it, start there, not with the failures. Read every solved rollout in full
> before you read a failed one, then read the failed ones against them and answer one question:
> what did the solved rollouts do that the failed ones did not?
file: `prompts/self_improvement_prompt.py`
>     if distill_block:
>         diagnose_prompt_out = distill_block + "\n" + diagnose_prompt_out

### 2. idea: Let code do the counting and the model do the reading: compute outcome tallies from run data and print them beside the model's observation, and tell the model not to restate counts.
file: `group_distill.py`
>                      Do NOT restate the tally here. A count computed from the run is printed
>                      directly under your sentence, and your own counts go in "evidence". Restating
>                      it risks showing the diagnosis two different numbers for the same thing. You
>                      are good at saying what you saw and bad at counting it; the counting is
>                      already done.
file: `group_distill.py`
> def measured(run: Path, instance: str) -> dict:

### 3. technique: Contrastive pairing: when a parent drew a failed instance that another member solved, the second improvement slot is filled with a member that solved it, so diagnosis sees a failing and a succeeding rollout of the same task.
file: `GEA_outer.py`
>             _m = random.choice(_sol)
>             selfimprove_entries[_i] = (f"{_pc}+{_m}", f"{_en}+{_en}")
>             safe_log(f"[contrast] {_pc} failed {_en}; second slot := {_m}, which solved it "

### 4. technique: The evolvable surface is fixed by an allowlist (coding_agent.py, harness_def.py, tools/, tests/, utils/) and a forbidden list (prompts, evaluation, LLM loop, outer loop); a child whose diff touches anything else is excluded from the archive.
file: `harness_def.py`
>     if bad:
>         return False, "edits outside the evolvable surface: " + ", ".join(bad)
file: `GEA_outer.py`
>                 ok, reason = harness_def.check_patch_paths(f.read())
>             if not ok:
>                 if logger:
>                     logger.info(f"{run_id}: {reason} -> excluded")

### 5. technique: Harness-owned truncation retry: when a reply hits max_tokens without a complete tool call, it is not treated as finished; the partial text is kept and the model is asked again with a short "issue the single next tool call" message, under a per-episode budget.
file: `llm_withtools.py`
>                 if getattr(r, 'stop_reason', None) != 'max_tokens':
>                     return r
>                 if check_for_tool_use(r, model=client_model):
>                     return r
>                 trunc_budget[0] -= 1
file: `harness_def.py`
> DEFAULT_TRUNCATION_RETRY_MESSAGE = (
>     "Your previous reply was cut off at the output token limit before it contained a "
>     "complete tool call. Keep this reply short: skip the explanation and issue the "
>     "single next tool call."
> )

### 6. technique: Long tool output is clipped for the distill agent: over 10000 characters, it gets the first 5000 and last 5000 characters, the elided count, and a hint to use head, tail, sed or a narrower pattern.
file: `group_distill.py`
>     "{% if output.output | length < 10000 -%}\n<output>\n{{ output.output -}}\n</output>\n"
>     "{%- else -%}\n<warning>\nThe output of your last command was too long. "
>     "Use head, tail, sed or a more selective pattern.\n</warning>\n"
>     "{%- set elided = output.output | length - 10000 -%}\n"
>     "<output_head>\n{{ output.output[:5000] }}\n</output_head>\n"

### 7. technique: Answer-leak prevention for self-improving agents: eval scripts that embed the gold test patch are deleted from the distill workspace, code hosts and search engines are mapped to 127.0.0.1 in agent containers, and package indexes are sealed after setup with a resolution check.
file: `group_distill.py`
>         + (f" ({gone} eval.sh removed, they embed the gold test patch)" if gone else ""))
file: `net_policy.py`
>     v4, v6 = resolves("ahostsv4", "pypi.org"), resolves("ahostsv6", "pypi.org")
>     if not v4.startswith("127.0.0.1"):
>         say(f"[net_policy] SEAL FAILED, pypi.org still resolves to {v4[:120] or '<nothing>'}")

### 8. instance: The distill prompt warns that an attempt is not a fix (a function that never fires, a no-op threshold, an ignored instruction) and asks the reader to quote the line that makes existing handling fire (unmeasured).
file: `group_distill.py`
> attempt is not a fix: a member can add a function that never fires, a threshold whose value makes it
> a no-op, or an instruction the model does not follow.
file: `group_distill.py`
>         "name the function that does and quote the line that makes it fire -- a function existing",
>         "is not the same as it running.",
