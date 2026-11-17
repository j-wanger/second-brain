---
repo: sydches__yuj
url: https://github.com/sydches/yuj
commit: 637310adde98affa2299726e16d01714a37fa14a
studied: 2026-11-16
files_read: [README.md, paper/README.md, paper/experiment.md, docs/compaction.md, docs/token_savings.md, docs/treatment.md, configs/treatment/README.md, configs/treatment/hurdle_dictionary.trace_nets.v1.tsv, configs/treatment/medicine_ladder.v1.tsv, scripts/llm_solver/harness/context_strategies/halflife_context.py, scripts/llm_solver/_shared/digest_core.py, scripts/llm_solver/harness/_loop/checkpoint_summary.py, scripts/llm_solver/harness/_loop/state_projection.py, scripts/llm_solver/bash_quirks/_output.py, scripts/llm_solver/trace_net_facts.py, config.toml]
---
Yuj is a terminal coding agent that doubles as a research harness for measuring how harness changes (context handling, stall detection, command safeguards) affect coding-agent results with the model held fixed. Its paper results compare a full-transcript control against a mechanical "treatment" package.

## Items

### 1. finding: Under tight context, mechanical harness treatment raised resolved tasks for Qwen3.6-35B-A3B on SWE-bench Verified at 20,480 tokens from 43 to 72 of 169, but at 262,144 tokens it was 102 vs 101.
file: `paper/README.md`
> | Qwen3.6-35B-A3B | SWE-bench Verified | 20,480 | 169 | 43 | 72 | 0.280 | 0.491 |
> | Qwen3.6-35B-A3B | SWE-bench Verified | 43,008 | 169 | 76 | 87 | 0.538 | 0.601 |
> | Qwen3.6-35B-A3B | SWE-bench Verified | 262,144 | 169 | 102 | 101 | 0.690 | 0.687 |
file: `paper/README.md`
> | Qwen3.6-35B-A3B | SWE-bench Pro | 49,152 | 316 | 31 | 72 | 0.152 | 0.327 |
> | Qwen3.6-35B-A3B | SWE-bench Pro | 262,144 | 316 | 101 | 99 | 0.448 | 0.445 |
limits: one control and one treatment run per task; the package is assigned as a whole so "It does not identify the separate contribution of each rule inside the package"; results come from recorded experiment versions and "have not been rerun" with later harness fixes; resolution tested with exact McNemar, F2PF with sign test.

### 2. finding: The same frozen treatment, untuned per model, raised resolved counts at a 20,480-token window on 169 SWE-bench Verified tasks for three other models: Devstral 22 to 53, Nemotron 16 to 25, Qwen3.8 32 to 54.
file: `paper/README.md`
> | Devstral Small 2 24B | SWE-bench Verified | 20,480 | 169 | 22 | 53 | 0.172 | 0.368 |
> | Nemotron-Cascade 2 30B-A3B | SWE-bench Verified | 20,480 | 169 | 16 | 25 | 0.120 | 0.183 |
> | Qwen3.8-27B | SWE-bench Verified | 20,480 | 169 | 32 | 54 | 0.204 | 0.353 |
file: `paper/experiment.md`
> The comparisons applied the same frozen treatment settings to Qwen3.6-35B-A3B,
> Devstral Small 2 24B, Nemotron-Cascade 2 30B-A3B, and Qwen3.8-27B. Each model
> had one compatibility setup shared by its control and treatment runs. The
> experiment did not retune any treatment rule for a model.
limits: one pair per task; quantized weights (Devstral and Nemotron Q4_K_M, Qwen3.8 UD-Q4_K_XL); 480-second total attempt budget; package effect only, not per-rule; not rerun on the current harness.

### 3. idea: Context-pressure handling matters most when the window is small; with ample context, the same mechanical trimming gives no gain, so harness changes should be evaluated at several window sizes.
file: `paper/README.md`
> | Qwen3.6-35B-A3B | FeatureBench | 47,104 | 183 | 2 | 3 | 0.105 | 0.196 |
> | Qwen3.6-35B-A3B | FeatureBench | 262,144 | 183 | 5 | 5 | 0.239 | 0.307 |

### 4. technique: "Halflife" context keeps the transcript chronological and untouched until the estimated prompt reaches activation_ratio 0.50 of the window, then keeps the newest 4 tool results verbatim and clips older ones to head/tail by age band (4096, 2048, 1024, 512, 256 chars) with an omission marker.
file: `scripts/llm_solver/harness/context_strategies/halflife_context.py`
>         activation_ratio: float = 0.50,
>         verbatim_tool_results: int = 4,
>         cap_7_chars: int = 4096,
>         cap_15_chars: int = 2048,
>         cap_31_chars: int = 1024,
>         cap_63_chars: int = 512,
>         cap_older_chars: int = 256,
file: `scripts/llm_solver/harness/context_strategies/halflife_context.py`
>         marker = (
>             f"[halflife: omitted {omitted} chars from older tool result; "
>             f"age={age}; tier={tier}; retrieval unverified]"
>         )

### 5. technique: Compaction is a last resort: after re-clipping, a deterministic digest capped at 10% of the window splits its entry budget 20% earliest and 80% most recent turns, keeps whole entries, and never loops.
file: `scripts/llm_solver/_shared/digest_core.py`
> DIGEST_CONTEXT_FRACTION = 0.10
> DIGEST_EARLY_FRACTION = 0.20
file: `docs/compaction.md`
> The deterministic digest uses at most 10% of the resolved context window. Yuj
> keeps the latest assistant and tool exchange outside the digest, so the digest
> does not repeat it. If all older entries fit, Yuj keeps them all. Otherwise it
> uses 20% of the digest entry allowance for the earliest entries and 80% for
> the most recent entries.
file: `docs/compaction.md`
> Only if the request still does not fit does
> Yuj make one compaction attempt. It ends the session as `context_full` if that
> replacement still cannot fit; it does not compact the same material in a loop.

### 6. technique: LLM checkpoint summaries must use seven fixed sections (long/mid/near-term goal, constraints, progress, key decisions, critical context) and are validated mechanically; invalid summaries fall back to the deterministic digest, and trace-derived file facts are appended after validation.
file: `scripts/llm_solver/harness/_loop/checkpoint_summary.py`
> CHECKPOINT_HEADERS: tuple[str, ...] = (
>     "Long-term goal",
>     "Mid-term goal",
>     "Near-term goal",
>     "Constraints",
>     "Progress",
>     "Key decisions",
>     "Critical context",
> )
file: `docs/compaction.md`
> A hook exception, unsupported value, bad boundary, or invalid summary falls
> back to the deterministic digest. The hook cannot disable the overflow check.

### 7. technique: Test-command output is parsed into a compact digest in context while the raw output is written to `.tool_output/` with a pointer; if the save fails, the raw result is kept instead of the lossy digest.
file: `scripts/llm_solver/harness/_loop/state_projection.py`
>                 pointer_line = sink_to_disk(session, result, turn)
>                 if not pointer_line:
>                     # A short digest cannot replace diagnostics whose saved
>                     # copy is unavailable. Preserve this stage's input.
>                     return result
>                 result = digest + "\n" + pointer_line

### 8. technique: Passing-test lines are stripped from test output and replaced by a count, without claiming the suite passed; exit status and failure lines carry the verdict.
file: `scripts/llm_solver/bash_quirks/_output.py`
>     Replaces lines containing passed_marker (but not failed_marker) with a
>     neutral omission count. It does not claim that the command or suite
>     passed; the exit status and retained failure lines own that verdict.

### 9. technique: Stall detection uses no model call: it checks hashes in the execution trace for repeated identical outputs or rereads after a gap with no source writes, then gives a fixed redirecting message.
file: `configs/treatment/hurdle_dictionary.trace_nets.v1.tsv`
> hurdle_dictionary_trace_nets_v1	repeat_wall	identical-repeat plateau or recurring failing output hash; the run re-issues the same probe or re-meets the same failure	same (args, output sha) as previous turn, or same failing sha >=3x in window	turns produce novel outputs; source edits landing
file: `paper/experiment.md`
> Treatment also checked fixed facts already present in the execution record for
> stalled patterns, such as repeated attempts producing the same failure. The
> checker used no model call.

### 10. technique: Every harness rewrite of a command, tool output or rendered context writes a ledger record with exact before/after UTF-8 byte counts and content hashes, so a "verbatim" control can be checked and the savings can be attributed.
file: `docs/token_savings.md`
> Whenever the harness changes a command, a tool result, a stored tool result,
> a rendered context, or an inserted model-facing message, it writes one
> `transformation` record. If the input and output are identical, it writes
> nothing.
file: `scripts/llm_solver/bash_quirks/_output.py`
>         get_ledger().record_transform(
>             bucket="bash_output_condense",

### 11. instance: The released code differs from the paper: the current trace_nets backend only records stall observations and does not apply the response ladder unless overlays are enabled explicitly (unmeasured).
file: `configs/treatment/README.md`
> These files retain the treatment response definitions. The current trace_nets
> backend records observations; it does not select hurdles or apply these overlays.
