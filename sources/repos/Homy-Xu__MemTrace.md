---
repo: Homy-Xu__MemTrace
url: https://github.com/Homy-Xu/MemTrace
commit: 5508f8be81025d8aa90726b1e06aef4ea484e577
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/reproducibility.md, results/README.md, results/manifests/release-gate.json, src/memtrace/context_runtime/pressure.py, src/memtrace/context_runtime/admission.py, src/memtrace/context_runtime/compaction.py, src/memtrace/contracts.py, src/memtrace/page_store/policy.py, src/memtrace/page_store/synopsis.py, src/memtrace/harness/memory_tools.py, src/memtrace/recall/retriever.py, src/memtrace/recall/service.py]
---
A research runtime that gives long-horizon coding agents (Codex CLI, mini-swe-agent) a memory of immutable, repository-state-bound execution traces, restored into working memory only after validation against the current repo. It reports no benchmark results: the release gate records the real-provider smoke runs as BLOCKED.

## Items

### 1. idea: Memory recalled after a context refresh must be checked against the current environment state (recorded revision, later corrections) before it re-enters context; structural proximity is not evidence that it still applies.
file: `README.md`
> 5. Admit a candidate only after Trace Validation and a State Alignment Check: its recorded repository state still matches, and no later trace has superseded it. A neighboring file or symbol is not, by itself, evidence that still applies.
file: `docs/architecture.md`
> The State
> Alignment Check determines whether the evidence still applies to the current
> task and Repository State, including whether a later Correction Trace has
> superseded it. Only validated evidence that fits the remaining context budget
> is loaded into Working Memory.

### 2. technique: Recall rejects a stored trace whose body digest no longer matches the index entry, or whose run, branch or (when exact revision is required) repository revision differs from the request.
file: `src/memtrace/recall/retriever.py`
> if digest({"groups": primitive(groups)}) != candidate.payload_digest:
>             raise ValueError("Memory Index candidate/trace body digest mismatch")
>         if any(
>             group.run_id != intent.run_id
>             or group.branch_id != candidate.branch_id
>             or (intent.require_exact_revision and group.revision_id != intent.revision_id)
>             for group in groups
>         ):
>             raise ValueError("Memory Index candidate/trace body scope mismatch")

### 3. technique: Context pressure is graded against an effective limit (model limit minus system overhead, tool schemas, output reserve, safety margin) with soft/urgent/hard thresholds at 0.60/0.75/0.85.
file: `src/memtrace/context_runtime/pressure.py`
> soft_ratio: float = 0.60
>     urgent_ratio: float = 0.75
>     hard_ratio: float = 0.85
file: `src/memtrace/context_runtime/pressure.py`
> return (
>             self.model_limit
>             - self.system_overhead
>             - self.tool_schema_tokens
>             - self.output_reserve
>             - self.safety_margin
>         )

### 4. technique: Under urgent/hard pressure, context artifacts are demoted one step at a time down a ladder FULL -> SEMANTIC_SLICE -> VERIFIED_SUMMARY -> HANDLE -> NONRESIDENT; pinned, current-milestone and handoff items are never demoted, a summary that fails verification drops to a handle, and an item without a source handle is not demoted.
file: `src/memtrace/contracts.py`
> class Representation(StrEnum):
>     FULL = "FULL"
>     SEMANTIC_SLICE = "SEMANTIC_SLICE"
>     VERIFIED_SUMMARY = "VERIFIED_SUMMARY"
>     HANDLE = "HANDLE"
>     NONRESIDENT = "NONRESIDENT"
file: `src/memtrace/context_runtime/compaction.py`
> if (
>             artifact.must_preserve
>             or artifact.current_milestone
>             or artifact.soft_pin_boundaries > 0
>             or "context:milestone_handoff" in artifact.entity_refs
>         ):
>             return None
file: `src/memtrace/context_runtime/compaction.py`
> target = Representation.VERIFIED_SUMMARY
>                 content = self._summary(artifact)
>                 verified = self._verify_summary(content, artifact)
>                 if not verified:
>                     if not artifact.source_handles:
>                         return None
>                     target = Representation.HANDLE
file: `src/memtrace/context_runtime/admission.py`
> # A recovered Slice is protected regardless of the pressure level
>             # observed at the instant it arrives.

### 5. technique: An offloaded trace stays in context only as a bounded synopsis plus an opaque MemoryRef, flagged "recall required before use"; the recall_memory tool tells the model to resolve the anchor before relying on it for a code, test or irreversible decision.
file: `src/memtrace/page_store/synopsis.py`
> recall_required_before_use: bool = True
>     authoritative_payload: str = "PAGE_STORE_ONLY"
>     summary_limitations: str = (
>         "This bounded synopsis preserves confirmed execution deltas, not full code, "
>         "tool output, rationale, or exact historical wording. Resolve its MemoryRef "
>         "through recall_memory before relying on omitted detail."
>     )
file: `src/memtrace/harness/memory_tools.py`
> "Resolve a visible compressed Memory Anchor before relying on it for a code, test, "
>                 "tool, or irreversible decision. Also use for a new historical semantic need. "
>                 "State what is needed and why; never guess internal trace IDs.

### 6. technique: The model writes to memory only semantic deltas that tools cannot capture (decisions, observations, rejected hypotheses, constraints, open questions), bound to file/symbol entities, once per reasoning boundary; reads, patches and test results are captured automatically.
file: `src/memtrace/harness/memory_tools.py`
> "Persist one coherent semantic delta that tools cannot prove by themselves, "
>                 "such as a confirmed implementation conclusion, a hypothesis rejected by "
>                 "observed evidence, a durable constraint, or an unresolved question.
file: `src/memtrace/harness/memory_tools.py`
> "Call it once at a coherent reasoning boundary, not for every read, patch line, "
>                 "test result, or intended next action; those are either captured automatically or "
>                 "remain the model's free execution choice."
file: `src/memtrace/harness/memory_tools.py`
> "implementation_decision",
>                                         "code_observation",
>                                         "rejected_hypothesis",
>                                         "constraint",
>                                         "unresolved_question",

### 7. instance: Eval receipts separate infrastructure failures from model-quality failures and never convert a launcher, provider, container or evaluator failure into a model score; reruns and regrades keep distinct provenance. (unmeasured)
file: `docs/reproducibility.md`
> A launcher, provider, container, evaluator, or network failure is
> recorded as `INFRA_OR_AGENT_FAILURE` and is never converted into a model score.
file: `docs/reproducibility.md`
> Cross-campaign summaries retain their component campaigns and are labeled as
> summaries. A score-only regrade, rerun, complete campaign, infrastructure
> failure, and model-quality failure remain distinct provenance classes.
