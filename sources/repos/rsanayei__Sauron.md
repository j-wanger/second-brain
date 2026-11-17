---
repo: rsanayei__Sauron
url: https://github.com/rsanayei/Sauron
commit: 4b65f4e4b13735966c05bad86cf8c94e4243b9a0
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/configuration.md, src/sauron/core/budgets.py, src/sauron/verifier/tools.py, src/sauron/verifier/evidence_store.py, src/sauron/verifier/runtime.py, src/sauron/verifier/prompts.py, src/sauron/verifier/consistency_check.py, src/sauron/verifier/clustering.py, src/sauron/env/sandbox.py]
---
Sauron is an agentic verifier that judges recorded agent runs against binary rubric criteria: an investigator queries the trace, final state and artifacts through bounded read-only tools, proposes evidence claims that a separate checker verifies against the resolved source, and finalizes verdicts under code-enforced rules.

## Items

### 1. idea: An agent verifier should treat final environment state as ground truth and the trace as process evidence; the agent's own narration of its work never counts as evidence.
file: `docs/architecture.md`
> - **State is ground truth; the trace is evidence of process.** Where the two
>   disagree (the trace reports a write the state does not contain), the conflict is
>   itself the finding and is cited from both sides.
> - **Assistant narration is never enough.** A claim the agent made about its own
>   work is not evidence that the work happened.
file: `src/sauron/verifier/prompts.py`
> Deliberately explicit and conservative: false awards are worse than
> false rejections when verdicts become reward signals.

### 2. technique: Evidence gate: a proposed claim is rejected unless its typed locator is schema-valid and resolves against the episode itself; mechanical claims are settled deterministically, the rest by an isolated LLM faithfulness check seeing only claim plus source.
file: `src/sauron/verifier/evidence_store.py`
> source, why_not = resolve_source(source_locator, self.bundle, claim=claim,
>                                                  mcp_registry=self.mcp_registry)
>                 if source is None:
>                     atom.verification_status = "rejected"
>                     atom.rejection_reason = why_not
>                 else:
>                     det = deterministic_verify(evidence_type, source_locator, support or {},
>                                                source, self.bundle, claim=claim)
file: `docs/architecture.md`
>    - the locator resolves against the episode itself (not against the view the
>      worker saw), so an invented locator cannot resolve;

### 3. technique: Verdict finalization is enforced in code: "uncertain" is refused, "awarded" needs at least one verified cited atom, and a not_awarded with no verified atom is recorded as evidence_missing; on budget expiry the model gets one finalize-only forced tool turn.
file: `src/sauron/verifier/runtime.py`
>     if verdict == "awarded" and not good_ids:
>         return False, (
>             "awarded requires at least one VERIFIED evidence id. "
file: `src/sauron/verifier/runtime.py`
>         msg = self.llm.chat(messages, system=self.system_prompt,
>                                 tools=[self.tools[-1]],  # toolset() puts finalize last
>                                 tool_choice={"type": "function", "function": {"name": "finalize"}})

### 4. technique: Oversized tool results (default cap 24_000 chars) are returned as a valid JSON envelope with original size, a head-heavy head/tail preview found by binary search, and a hint to narrow the query.
file: `src/sauron/verifier/tools.py`
> MAX_TOOL_RESULT_CHARS = max(1, int(os.environ.get("SAURON_MAX_TOOL_RESULT_CHARS") or 24_000))
file: `src/sauron/verifier/tools.py`
>     available = max_chars - len(marker)
>     tail = available // 4
>     head = available - tail
file: `src/sauron/verifier/tools.py`
>         return json.dumps({
>             "result_truncated": True,
>             "original_chars": len(serialized),
>             "preview": _head_tail_preview(serialized, preview_chars),
>             "hint": "Use a narrower query or an offset-bounded read.",
>         }, ensure_ascii=False)

### 5. technique: Cache-aware token budget: prefix-cache-hit input tokens count against the session token cap at weight 0.1, so re-billed history does not exhaust long sessions; billed cost is unaffected.
file: `src/sauron/core/budgets.py`
>         if self.cache_discount >= 1.0:
>             return total_delta
>         cached = min(max(cached_delta, 0), max(total_delta, 0))
>         return total_delta - cached + round(self.cache_discount * cached)
file: `src/sauron/core/budgets.py`
> DEFAULT_CACHE_DISCOUNT = 0.1
file: `docs/configuration.md`
> | `cache_discount` | 0.1 | the weight at which provider cache-hit input tokens count against the token budget. It changes only how fast the budget is consumed: billed cost and the raw token usage recorded in run logs are unaffected. The proxy billed cache hits at about a tenth for GPT-5.6 Sol, the flagship tested at the time, so 1.0 exhausts long sessions well before the uncached work reaches the cap; 0.1 removed budget expiry on the long-trace corpora at no cost and was cost-neutral on the others. The exact weight is recorded in `config.json`, in each session's `shared_session_totals.cache_aware_clock` and in budget snapshots |

### 6. finding: Clustering criteria that need the same evidence into one session: cap 12 gave identical quality at -28% cost and -39% tokens versus cap 6, on 98 high-rubric criteria.
file: `src/sauron/verifier/clustering.py`
> # Default cap validated 2026-07-15 (results/capab_c6 vs capab_c12, 98 high-rubric
> # criteria): cap 12 = identical quality, -28% cost, -39% tokens vs cap 6. The
> # planner's natural demand on ~50-rubric tasks is 8-13; cap 6 saturates and
> # forfeits amortization. Very large rubrics (100-200+) should re-test 16-24.
file: `src/sauron/verifier/clustering.py`
> A fixed batch size b amortizes inspection over an ARBITRARY set of criteria
> and pays for it in diluted attention (in batch-size sweeps b=1 has the best F1).
limits: 98 criteria, one comparison (cap 6 vs 12); the code comment says very large rubrics (100-200+) should re-test 16-24; model not stated in the comment.

### 7. technique: Cluster planner output is repaired by a deterministic validator (drop unknown ids, dedupe, split oversize, add missing as singletons) and falls back to singletons, so planning can lose savings but cannot change what is judged.
file: `docs/architecture.md`
>    criteria into clusters that want the same evidence. A deterministic validator
>    repairs common defects (drops unknown ids, keeps the first of duplicates, splits
>    oversize clusters, adds missing ids as singletons) and falls back to singletons
>    when a plan is unusable, so clustering can fail to save work but cannot change
>    what gets judged.
file: `src/sauron/verifier/clustering.py`
> Allocation is planned, never self-selected (measured: roots do not
> volunteer to share or delegate).

### 8. finding: Deterministic shortcuts replacing LLM checks were validated on held-out atoms: artifact-existence routing agreed 23/23 and shipped; tool-argument-match routing disagreed on 2 of 18 (both false positives) and was reverted.
file: `src/sauron/verifier/evidence_store.py`
>         # Validated 2026-07-10 against 23 real held-out atoms (23/23 agreement with the
>         # historical LLM verdict) before shipping.
>         # A broader sweep the same day found every OTHER non-deterministic evidence_type has
>         # a substantial real rejection rate (7-58%), so if this specific carve-out is ever
file: `src/sauron/verifier/evidence_store.py`
>     # NOTE: tool_argument_match was tried and reverted (2026-07-10) — validated against
>     # 18 real held-out atoms it would have routed deterministically, 2 disagreed, both
>     # false positives (claim asserted more than "these args were passed" — e.g. ordering
>     # ("first tool calls"), success ("was retrieved"), or a negation — that structural
>     # support.arguments doesn't capture, but the LLM correctly rejected). Real claims
limits: 23 and 18 held-out atoms respectively; agreement measured against historical LLM verdicts, not human labels.

### 9. finding: A coverage check on awards for universally quantified criteria (all, every, none) rejected about a third of the awards it checked on the long-trace corpus, at about ten cents per hundred tasks on the app-trajectory corpus.
file: `docs/configuration.md`
> | `coverage_check_min_criteria` | 8 | in sessions of at least this many criteria, an award on a criterion with universal or absence language (every, all, each, none, never, ...) must pass a check that the cited atoms cover all instances, not a subset. Reject-with-reason: the worker may cite more evidence or withhold. 0 turns the check off. On the long-trace corpus it rejected about a third of the awards it checked; on the app-trajectory corpus it costs about ten cents per hundred tasks and removed the quantified false-award class in the runs that used it. |
limits: none stated (approximate figures; corpus sizes and models not given here).

### 10. technique: Task-wide consistency check: verdict pairs citing the same canonical source fact with opposite polarity get one bounded LLM re-check; only a rejected flag is reopened as a single-criterion re-judge, never flipped mechanically.
file: `src/sauron/verifier/consistency_check.py`
> FINALIZED verdicts (their cited verified atoms) and the finalize attempts each
> session recorded. A verdict citing evidence whose canonical SOURCE/FACT is used
> elsewhere in the same task with the OPPOSITE support polarity — one award, one
> flag — is a conflict candidate. A fired conflict queues exactly ONE bounded LLM
> re-check per group (reject-with-reason). The check never flips or merges
> verdicts mechanically: only the FLAG side of a rejected check is reopened, by

### 11. technique: Prompt layout for prefix caching: task-invariant content (task prompt, response, metadata) precedes the criterion text so sibling criteria share a cacheable prefix.
file: `src/sauron/verifier/prompts.py`
> # Task-invariant content (prompt/response/metadata — identical across every criterion of one
> # task) comes BEFORE criterion_text so sibling criteria's root loops share a cacheable prefix;
> # criterion_text (the only thing that varies within a task) goes last (prefix-caching lever).

### 12. instance: Delegating a long trace slice to a sub-verifier in a separate context is implemented but disabled, because evaluated long-horizon tasks did not benefit (unmeasured).
file: `docs/architecture.md`
> context instead of the worker's own. The long-horizon agentic tasks evaluated so far
> have yet to benefit from this delegation, so it is off and no released entry point
> or prompt uses it.
