---
repo: microsoft__agentrx
url: https://github.com/microsoft/agentrx
commit: 7a18c79708e7671be15124460f4f7296107c2a55
studied: 2026-11-16
files_read: [README.md, agentrx/invariants/checker.py, agentrx/invariants/static_invariant_generator.py, agentrx/invariants/dynamic_invariant_generator.py, agentrx/judge/judge.py]
---
Research pipeline (arXiv 2602.02475) for diagnosing failed agent trajectories: normalize logs into a trajectory IR, have an LLM synthesize static (policy/tool-schema) and dynamic (per-step) invariants as Python or rubric checks, run them step by step into a violation log, and give that log to an LLM judge that picks the critical failure step and one of 10 failure categories. The README claims gains over baselines but the repo states no numbers.

## Items

### 1. idea: Localize agent failures by first producing an auditable log of constraint violations with evidence, then letting a judge reason over that log, instead of asking a judge to read the raw trajectory alone.
file: `README.md`
> It synthesizes constraints (invariants), evaluates them step-by-step, and produces an auditable validation log of constraint violations with associated evidence. An LLM-based judge uses this log to localize the critical step and classify the failure into a grounded 10-category taxonomy.

### 2. technique: An LLM turns a domain policy into executable Python assertions tied to tool-call triggers (preconditions, ordering, business rules, single-use limits); dynamic invariants are generated per step and must not duplicate static ones.
file: `agentrx/invariants/static_invariant_generator.py`
> You must extract checkable rules that can be programmatically verified when specific tool calls are made during an agent's execution.
file: `agentrx/invariants/dynamic_invariant_generator.py`
> 2) Not already covered by any static invariant
> 3) Be high-signal for catching likely failures (computation/aggregation, cross-tool consistency, provenance, temporal prerequisites)
> 4) Be step-specific via event_trigger so it triggers only where it matters

### 3. technique: LLM-generated check code runs via exec with a restricted builtins dict and an import allowlist of 8 stdlib modules; this is in-process restriction, not an isolation boundary (`type` is exposed).
file: `agentrx/invariants/checker.py`
> _allowed_modules = {"json", "re", "math", "datetime", "collections", "itertools", "functools", "string"}
file: `agentrx/invariants/checker.py`
> "isinstance": isinstance, "type": type,

### 4. technique: Natural-language checks use a rubric algorithm biased against false failures: each criterion is CLEAR_PASS, CLEAR_FAIL or UNCLEAR, UNCLEAR is discarded, and missing evidence yields pass.
file: `agentrx/invariants/static_invariant_generator.py`
> Step 2: Discard ALL criteria marked as UNCLEAR from consideration.
file: `agentrx/invariants/static_invariant_generator.py`
> Ambiguity or missing evidence leads to PASS, not FAIL.

### 5. technique: The judge is told violations may be false positives, and has an alternative two-phase mode: one call picks the failure step index, a second call classifies the category given that index, each with up to 3 parse retries.
file: `agentrx/judge/judge.py`
> Each invariant returns a boolean, and if it returns false, it indicates a violation. Note that some violations may be false positives and not all violations may be relevant to the root cause failure.
file: `agentrx/judge/judge.py`
> user_message_b = f"{user_message}\n\nFAILURE STEP INDEX: {failure_index}\n\n"
file: `agentrx/judge/judge.py`
> max_retries = 3

### 6. instance: A 10-category agent failure taxonomy separating agent errors (plan adherence, invented information, invalid invocation, misread tool output, intent misalignment) from environment causes (underspecified intent, unsupported intent, guardrails, system failure) plus Inconclusive. (unmeasured)
file: `README.md`
> | 2 | **Invention of New Information** | Fabricates or omits ungrounded facts |
> | 3 | **Invalid Invocation** | Malformed tool call (wrong args/types/schema) |
> | 4 | **Misinterpretation of Tool Output** | Incorrect reasoning about tool results |
file: `README.md`
> | 9 | **System Failure** | Infra errors (timeouts, unreachable endpoints) |
> | 10 | **Inconclusive** | Insufficient evidence to classify |
