---
repo: microsoft__AutoSaddler
url: https://github.com/microsoft/AutoSaddler
commit: e841543ce6cf6bdf690e65134b12a829ec9f66d1
studied: 2026-11-16
files_read: [README.md, docs/v2-architecture.md, src/autosaddler/v1/README.md, src/autosaddler/v2/core/policies.py, src/autosaddler/v2/plugins/meta_are/prompt_pack.py, src/autosaddler/v2/plugins/meta_are/verification.py, src/autosaddler/v2/plugins/meta_are/skills/capability-patch/SKILL.md, src/autosaddler/v2/plugins/meta_are/skills/steering-patch/SKILL.md, src/autosaddler/v2/plugins/meta_are/skills/patch-verification/SKILL.md, src/autosaddler/v2/prompting/methodology/system/optimizer-invariants.md, src/autosaddler/v2/prompting/methodology/prompts/diagnose-method.md, src/autosaddler/v2/prompting/methodology/prompts/evolve-method.md, src/autosaddler/v2/prompting/methodology/prompts/reflect-method.md, src/autosaddler/v2/prompting/methodology/skills/causal-diagnosis/SKILL.md, src/autosaddler/v2/prompting/history.py, src/autosaddler/v2/core/attempts.py, configs/v2/meta_are_smoke.yaml, configs/v2/meta_are_full.yaml]
---
AutoSaddler is an automatic harness optimizer: a coding agent reads failed execution traces of a task agent, patches the harness (prompts, tools, hooks, loop code), and an engine accepts only patches that measurably improve matched training cases, keeping an append-only evolution graph of candidates and lessons.

## Items

### 1. finding: Trace-driven harness optimization raised test Pass@1 by 9.0 pp on GAIA2 (53.0 to 62.0), 9.6 pp on SWE-Bench Pro (37.3 to 46.9) and 10.0 pp on Terminal-Bench 2.0 (40.0 to 50.0)
file: `README.md`
> Preliminary results report the following test Pass@1 scores across benchmarks and agent harnesses:
>
> | Benchmark | Base agent harness | Base Pass@1 | AutoSaddler Pass@1 | Improvement |
> |---|---|---:|---:|---:|
> | GAIA2 | Default ReAct agent | 53.0 | **62.0** | **+9.0 pp** |
> | SWE-Bench Pro | SWE-agent | 37.3 | **46.9** | **+9.6 pp** |
> | Terminal-Bench 2.0 | Terminus 2 | 40.0 | **50.0** | **+10.0 pp** |
limits: marked "Preliminary"; produced with the legacy V1 implementation ("the research-quality implementation used for the experiments in the arXiv paper"); task/optimizer models, seeds and trial counts not stated in the repo (deferred to the paper); only the GAIA2 harness integration ships in this repo.

### 2. idea: Treat the agent harness (prompts, tool definitions and implementations, hooks, loop logic) as the thing to optimize from failure traces, not model weights, and require a causal first-divergence diagnosis before any patch
file: `src/autosaddler/v2/prompting/methodology/system/optimizer-invariants.md`
> AutoSaddler improves a harness through repeated evidence-driven changes. It
> does not train model weights. Instead, it evaluates candidates on sampled
> training cases, diagnoses failures from staged evidence, proposes a small
> change, measures the result on the same cases, and records reusable lessons.
file: `src/autosaddler/v2/prompting/methodology/prompts/diagnose-method.md`
> An evaluator rationale is a lead, not a root cause. The earliest divergence
> must be traced to the candidate surface that controlled the observed decision
> or behavior before proposing a patch.

### 3. technique: A child harness is accepted only if its mean score over matched valid (case, repetition) pairs on the identical training batch strictly exceeds the parent's; only accepted children get a development evaluation, and the best development mean is returned
file: `src/autosaddler/v2/core/policies.py`
> matched = [
>             (key, parent_by_key[key], child_by_key[key])
>             for key in sorted(parent_by_key)
>             if parent_by_key[key].is_valid and child_by_key[key].is_valid
>         ]
file: `src/autosaddler/v2/core/policies.py`
> accepted = after > before
file: `src/autosaddler/v2/core/policies.py`
> class FullOnAcceptDevelopment:
>     def decide(self, verdict: PatchVerdict) -> DevelopmentDecision:
>         return DevelopmentDecision(
>             evaluate=verdict.accepted,

### 4. technique: Phased Capability-to-Steering schedule: the first N iterations (1 in smoke, 25 in full config) may change code/tools; later "steering" iterations may only touch declarative guidance or hook.json, and the verifier rejects any Python change
file: `src/autosaddler/v2/plugins/meta_are/prompt_pack.py`
> patch_phase = "capability" if iteration + 1 <= self.capability_phase_iterations else "steering"
file: `src/autosaddler/v2/plugins/meta_are/verification.py`
> if context.patch_label == "steering" and python_paths:
>             return _rejected(
>                 "steering_scope",
>                 "Steering-phase mutations may change hook configuration only, not Python control flow",
file: `configs/v2/meta_are_full.yaml`
>     capability_phase_iterations: 25
file: `configs/v2/meta_are_smoke.yaml`
>     capability_phase_iterations: 1

### 5. technique: Anti-overfitting verifier: any changed harness file containing a training case identifier is rejected, alongside compile, hook-schema and mutation-scope checks; development data is quarantined from diagnosis and seen only as aggregates
file: `src/autosaddler/v2/plugins/meta_are/verification.py`
> matched = next((case_id for case_id in self.train_case_ids if case_id in text), None)
>             if matched is not None:
>                 return _rejected(
>                     "anti_cheating",
>                     f"Candidate content contains a configured training case identifier: {matched}",
file: `docs/v2-architecture.md`
> Train evidence can include case-level traces and scores. Development data is quarantined from
> diagnosis: it is used for ranking and exposed to reflection only through permitted aggregate
> feedback. Test payloads are outside optimization and are not opened by the engine.

### 6. instance: Prefer targeted PreToolUse hook reminders over always-on prompt rules for tool-specific guidance, and edit or consolidate existing instructions instead of appending competing ones (unmeasured)
file: `src/autosaddler/v2/plugins/meta_are/skills/steering-patch/SKILL.md`
> Prefer correcting, replacing, or consolidating an existing instruction over
> appending a competing rule. Keep guidance short, operational, conditional, and
> general across GAIA2 scenarios. Check the complete surrounding prompt for
> contradictions and avoid absolute rules that suppress valid behavior.
>
> Use always-on guidance only for behavior that applies broadly. If guidance is
> specific to one tool boundary, prefer a targeted PreToolUse reminder.

### 7. instance: When a tool's capability or signature changes, update every agent-facing docstring and prompt in the same patch so the model can discover it (unmeasured)
file: `src/autosaddler/v2/plugins/meta_are/skills/capability-patch/SKILL.md`
> When capability, signature, output, side effect, or constraint changes, update
> every affected agent-facing docstring or prompt in the same mutation. Confirm
> the rendered tool description teaches the model how and when to use the new
> behavior.

### 8. instance: Reflection after each experiment records only evidence-supported reusable lessons, classified fixed/regressed/still-failing/still-passing/uncertain, and treats score change without a mechanism link as correlation (unmeasured)
file: `src/autosaddler/v2/prompting/methodology/prompts/reflect-method.md`
> Link the exact changed unit to the first before/after behavioral divergence.
> Ask whether the candidate change altered information, capability, decision, or
> runtime behavior in the way the diagnosis predicted. A score change without
> that link is correlation, not a demonstrated mechanism.

### 9. instance: Durable, event-sourced optimizer runs: events.jsonl is authoritative, retries and evaluation attempts are reused on resume instead of re-paid, and run IDs are reusable only with byte-identical inputs (unmeasured)
file: `docs/v2-architecture.md`
> Retries are durable. A resumed run reuses completed operations and evaluation attempts instead of
> paying for them again. Exhausted evolution retries fail the run because selection lineage would be
> undefined. Exhausted diagnosis retries record a no-proposal iteration; exhausted reflection retries
> abandon only that deferred reflection.
