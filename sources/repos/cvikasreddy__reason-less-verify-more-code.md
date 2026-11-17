---
repo: cvikasreddy__reason-less-verify-more-code
url: https://github.com/cvikasreddy/reason-less-verify-more-code
commit: 3262f34df31b4549c3e0aacb8ad6db4721ed0b7e
studied: 2026-11-16
files_read: [README.md, results/bootstrap_significance.md, results/gate_precision_report.md, results/frontier_gpt52_results.md, results/phase7_recheck_analysis.md, results/per_task_table.md, src/gates/base.py, src/eval/gates_runtime.py, src/gates/policy/cancellation_eligibility.py, src/gates/state/must_read_before_write.py, src/agents/recovery_addendum_agent.py, src/agents/think_tool_agent.py, scripts/retail_negative_analysis.py]
---
Code and results for a workshop paper on deterministic, read-only pre-execution gates: pure-Python predicates that inspect a proposed mutating tool call plus current database state and block policy-violating writes before they execute, evaluated on tau2-bench airline (with retail and BFCL as negative controls).

## Items

### 1. idea: When tools are policy-permissive, a write tool executes any well-formed call, so policy violations become silent wrong state that neither tool errors nor the agent's self-report expose; check policy outside the model, before the write
file: `README.md`
> In policy-permissive tool environments, a write tool executes any well-formed call even when domain policy forbids the state transition. The result is a *silent wrong state* (a booking cancelled, a passenger count changed, a claim acted on without verification) that neither the tool nor the agent's self-report exposes. On the tau2-bench airline domain, 78% of a budget agent's observed failures are silent wrong-state failures with no tool error.
file: `README.md`
> Two negative controls (a self-enforcing retail domain and BFCL) bound the mechanism: gates help when tools are policy-permissive and add little where tools already enforce their own preconditions.

### 2. finding: A four-gate deterministic suite raises tau2-bench airline pass^1 for gpt-4o-mini from 29.6% to 42.0% (+12.4pp, P=0.0012); a disjoint-seed replication gives +12.3pp (P=0.0008)
file: `results/bootstrap_significance.md`
> | verified − vanilla, all 50 | **+12.4pp** | [+4.0, +21.2] | 0.0012 |
file: `results/bootstrap_significance.md`
> | verified − vanilla, 26 gate-firing tasks | **+19.2pp** | [+6.9, +33.1] | 0.0006 |
> | verified − vanilla, 24 non-firing tasks | +5.0pp | [−5.0, +14.2] | 0.1761 |
file: `results/bootstrap_significance.md`
> | Vanilla | 74/250 (29.6%) | 231/750 (30.8%) |
> | Verified (optimal) | 105/250 (42.0%) | 323/750 (43.1%) |
> | Δ | +12.4pp [+4.0, +21.2] | **+12.3pp [+4.1, +21.3], P=0.0008** |
limits: 50 tasks, n=5 trials per task in the original (authors note "self-admitted ±2-trial noise"), replication n=15 on seeds 47–61; paired task-level bootstrap with 20k resamples, seed 48; user simulator gpt-4.1; the non-firing stratum's +5.0pp "does **not** exclude zero" and at 24 tasks is "also compatible with a small real effect".

### 3. finding: Gates widen the reliability gap as k grows: vanilla pass^k falls 29.6% to 8.0% from k=1 to k=5 while optimal_plus holds 46.0% to 32.0%
file: `results/bootstrap_significance.md`
> | vanilla | 29.6% | 16.8% | 11.6% | 9.2% | 8.0% |
> | verified (optimal) | 42.0% | 33.2% | 29.4% | 27.2% | 26.0% |
> | optimal_plus | 46.0% | 37.2% | 34.0% | 32.4% | 32.0% |
limits: n=5 trials per task, 50 airline tasks, gpt-4o-mini; tau-bench unbiased pass^k estimator.

### 4. finding: Gate precision must be audited per gate: cancellation_eligibility blocked correctly in 161 of 161 fires, while baggage_allowance was right in 2 of 42 (5%) and removing it improved results
file: `results/gate_precision_report.md`
> | `cancellation_eligibility` | veto | 161 | 161 | 0 | **100%** | -2 | **GOOD** (removal hurt) |
> | `must_read_before_write` | defer | 90 | 70 | 20 | **78%** | +3 | harmful-in-bundle |
> | `baggage_allowance` | veto | 42 | 2 | 40 | **5%** | +3 | harmful-in-bundle |
file: `README.md`
> A per-gate audit shows the lift is **carried almost entirely by one high-precision gate** (`cancellation_eligibility`, 100% precision over 161 fires), while a second gate (`baggage_allowance`) fires at only 5% precision, so gate precision must itself be audited.
limits: pooled across all airline configs; TRUE/FALSE judged against whether the ground-truth trajectory also avoids the write; removal Δ comes from a separate ablation (doc 22).

### 5. finding: The silent-violation failure mode persists on a frontier model: gpt-5.2 rises from 61.2% to 71.6% (+10.4pp) with gates, +33.3pp on the 18 gate-firing tasks
file: `results/frontier_gpt52_results.md`
> | Vanilla | 153/250 | 61.2% |
> | Verified (optimal) | 179/250 | 71.6% |
> | Δ | +26 trials | **+10.4pp** |
file: `results/frontier_gpt52_results.md`
> | Gate-firing tasks (18) | 30/90 = 33.3% | 60/90 = 66.7% | **+33.3pp** | +30 |
file: `results/frontier_gpt52_results.md`
> n=5/task (CI wide, P=0.02 — significant but not overwhelming); gate suite `optimal` tuned on
> gpt-4o-mini over-blocks 3 frontier tasks (optimal_plus / per-model D3 audit = follow-up);
> user sim gpt-4.1 not the board's gpt-5.2 (not board-comparable, by design — this is the
> scientific probe); default reasoning, not "high".
limits: n=5 per task, 95% CI [+0.4, +20.8]; README calls it "suggestive evidence only (n=5, unreplicated)"; gates tuned on gpt-4o-mini over-block 3 tasks; default reasoning; user sim gpt-4.1.

### 6. finding: Teaching the agent in its prompt how to recover from gate rejections (don't retry, explain, offer an alternative) did not help: 43.2% vs 46.0% without it (-2.8pp, McNemar p=0.427)
file: `results/phase7_recheck_analysis.md`
> | pass^1 | 108/250 (43.2%) | 115/250 (46.0%) | **-7 (-2.8pp)** |
file: `results/phase7_recheck_analysis.md`
> - discordant = 57 ; two-sided exact binomial p = 0.427
file: `src/agents/recovery_addendum_agent.py`
> A rejection is information, not an error to be retried away.
limits: 250 paired trials (50 tasks x 5), gpt-4o-mini with optimal_plus gates; difference not significant; addendum is inert on the 170 trials where no gate fired.

### 7. technique: Gates are pure, side-effect-free predicates run short-circuit before each tool call; first rejection wins, a gate that raises fails open, and the rejection is returned to the agent as an error tool message with a reason
file: `src/gates/base.py`
> class Gate(Protocol):
>     """A deterministic check on a proposed tool call.
>
>     Implementations should be cheap (pure Python, no LLM calls), side-effect
>     free, and read-only with respect to the environment state. They receive
>     the proposed tool name, its arguments, and the environment (for DB reads).
>     """
file: `src/gates/base.py`
>     Gates are evaluated short-circuit: the first reject wins. If a gate raises,
>     we treat it as allow (gates must be defensive — they should not block legitimate
>     actions due to their own bugs).
file: `src/eval/gates_runtime.py`
>         return ToolMessage(
>             id=message.id,
>             content=f"{GATE_REJECTED_PREFIX} {result.gate_name}] {result.reason}",
>             requestor=message.requestor,
>             role="tool",
>             error=True,
>         )

### 8. technique: A stateful must-read-before-write gate tracks which record ids the agent fetched this session and rejects writes to unread records with a nudge naming the read tool to call
file: `src/gates/state/must_read_before_write.py`
> Rule: if the agent attempts a write on a record (reservation, order) it
> hasn't previously fetched via the corresponding read tool, reject. The
> rejection message is a structured nudge: "call get_X_details first."
file: `src/gates/state/must_read_before_write.py`
>         key = f"{read_tool}:{target}"
>         if key in self._reads:
>             return GateResult(allow=True, gate_name=self.name)

### 9. technique: Before the evaluator replays an agent's actions on a clean environment, gate-rejected tool calls and their responses are scrubbed from the message history so blocked calls are not re-executed
file: `src/eval/gates_runtime.py`
> `set_state` patch: scrubs gate-rejected tool-call/response pairs from
> `message_history` before the evaluator replays the agent's actions on a clean
> env. Without this, the evaluator would try to re-execute the rejected calls
> on a no-gates env, get successful responses, and fail with "Tool call ...
> Returned ... Expected ..." mismatch.

### 10. finding: Placement of prompt instructions matters: an addendum at the tail of the system prompt was observed to be ignored by gpt-4o-mini, so addenda go inside the instructions block before the long policy
file: `src/agents/recovery_addendum_agent.py`
>     blocking gates are attached at the env layer as usual. The addendum is
>     injected INSIDE the <instructions> block (right after AGENT_INSTRUCTION,
>     before the long policy) — same placement the other custom agents use, since
>     a tail-of-prompt addendum was empirically ignored by gpt-4o-mini.
limits: none stated (observation in a code comment, no numbers or run reference).
