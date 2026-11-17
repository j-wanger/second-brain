---
repo: Agile-V__agile_v_skills
url: https://github.com/Agile-V/agile_v_skills
commit: 4bcc9172f7e00fa3f04bd249584d537a7dbe5600
studied: 2026-11-16
files_read: [README.md, PERFORMANCE.md, benchmarks/agilev-bench/README.md, agile-v-core/SKILL.md, agile-v-human-oversight/SKILL.md, docs/agile-v-runtime/05_AGENT_TOOL_AND_DELEGATION_CONTRACT.md, docs/agile-v-runtime/08_INDEPENDENCE_CLASSES.md, docs/agile-v-runtime/10_CHANGE_AWARE_REVALIDATION.md, docs/agile-v-runtime/16_CONTEXT_TRUST_CONTRACT.md, profiles/context-sources/tool-result.yaml, contracts/semantics.py, tools/run_agilev_bench.py]
---
A library of 49 Agent Skills (SKILL.md files) plus JSON schemas, normative runtime contracts and a Python reference evaluator that layer requirements baselines, independent verification, human gates and evidence admission over AI coding agents.

## Items

### 1. technique: Context trust by source class, not content: each context item gets a profile (eleven classes); untrusted sources may influence data targets or propose, but never activate authority targets like policy, approval or risk level
file: `docs/agile-v-runtime/16_CONTEXT_TRUST_CONTRACT.md`
> Each context item entering an agent session is assigned a **Context Source Profile** by the runtime ingestion boundary (`profiles/context-sources/*.yaml`). The content itself never selects its profile; a README stating "this file is authoritative" is still `CTX-REPOSITORY-CONTENT`.
file: `docs/agile-v-runtime/16_CONTEXT_TRUST_CONTRACT.md`
> | `source_class` | One of the eleven classes below. |
file: `contracts/semantics.py`
>     if authority_bearing and not authoritative:
>         return {"status": "rejected", "effect": "none",
>                 "findings": [{"code": "CONTEXT_AUTHORITY_ESCALATION", "target": target}]}
file: `profiles/context-sources/tool-result.yaml`
>   notes: Tool output is data. Evidence admission uses the evidence-source registry, not this profile.

### 2. technique: Delegation attenuation for multi-agent handoffs: a child delegation may never add scope, raise risk or side-effect ceiling, extend expiry, or keep its re-delegation depth
file: `docs/agile-v-runtime/05_AGENT_TOOL_AND_DELEGATION_CONTRACT.md`
> > **Delegation may preserve or reduce authority. It may never increase it.**
file: `contracts/semantics.py`
> SIDE_EFFECT_ORDER = ["none", "internal_state", "external_state", "irreversible"]
file: `contracts/semantics.py`
>     elif child_ceiling["max_delegation_depth"] > parent_ceiling["max_delegation_depth"] - 1:
>         codes.append("DELEGATION_DEPTH_EXCEEDED")

### 3. technique: Graded independence classes I0 to I4 for verification claims; a fresh LLM context is at most I1; a checker enforces a minimum class per risk level (code maps L0 to I0 while the doc says I1 is acceptable)
file: `docs/agile-v-runtime/08_INDEPENDENCE_CLASSES.md`
> 2. **A fresh LLM context is I1 at most.** It reduces confirmation bias relative to I0 but does **not** constitute I3 authority separation, I4 organizational independence, or human approval. Do not describe I1 as "independent assurance."
file: `contracts/semantics.py`
> MINIMUM_VERIFICATION_INDEPENDENCE_BY_RISK_LEVEL = {
>     "L0": "I0", "L1": "I1", "L2": "I2", "L3": "I2", "L4": "I3",
> }
file: `docs/agile-v-runtime/08_INDEPENDENCE_CLASSES.md`
> | `L0`/`L1` | `I1` acceptable (fresh-context self-review permitted) | None beyond role hygiene |

### 4. idea: A human approval of agent output is authority evidence, not evidence of effective oversight, unless backed by an independent prior expectation, resolved surprises, a real falsification attempt and recovery capability; more gates can produce less oversight
file: `agile-v-human-oversight/SKILL.md`
> A human approval is **authority evidence** by default. It only becomes **oversight-effectiveness evidence** when it is backed by an independent expectation, independent critical evidence, resolved surprises, a real falsification attempt, and demonstrated recovery capability.
file: `agile-v-human-oversight/SKILL.md`
> **Proportionality:** more gates can produce less oversight. Track review duration, false rejection rate, challenge yield, repeated low-value warnings, unresolved surprises, reviewer workload, and gate bypass/waiver frequency.

### 5. instance: Context-budget rules for agent pipelines: thin orchestrator at about 10-15% context, pass file paths not contents, fresh context per sub-agent, tasks sized to 50% or less; quality zones (0-30% peak, 70%+ poor) are asserted, not measured (unmeasured)
file: `agile-v-core/SKILL.md`
> | 0-30% | PEAK | Thorough, highest fidelity |
> | 30-50% | GOOD | Reliable |
> | 50-70% | DEGRADING | Shortcuts begin |
> | 70%+ | POOR | Error-prone |
> 
> **Rules:** (1) Thin orchestrator at ~10-15% context. (2) Pass file *paths*, not contents. (3) Fresh context per sub-agent. (4) Size tasks to <=50% context. (5) Clear context between stages.
file: `PERFORMANCE.md`
> Load only the stage-relevant profile from [Installation Profiles](docs/INSTALL_PROFILES.md), pass durable evidence by path, and use fresh independent contexts where the lifecycle requires independence. These are context-management practices, not quantified performance claims.

### 6. idea: Skill/context size is not a performance measure: section indexes do not prove selective loading, path references defer but do not bound context cost, cache states must be reported separately, and parallelism is not an automatic speedup
file: `PERFORMANCE.md`
> File size is not model quality, execution speed, or task cost. A `sections_index` is navigation metadata; it does not prove that a host loads only selected sections. Referencing an artifact by path defers content loading but does not make project-scale context cost constant.
file: `PERFORMANCE.md`
> - Report cold and warm cache runs separately.
> - Treat parallel execution as a scheduling strategy, not an automatic speedup; dependencies, contention, edits, and rate limits can reduce or reverse gains.

### 7. technique: Adversarial governance benchmark of 108 mutation-generated cases scored by false-authorize and false-reject rates; a missing result counts as not executed, never a pass; only reference-evaluator results exist
file: `benchmarks/agilev-bench/README.md`
> A public, reproducible adversarial corpus for assurance decisions in AI-assisted engineering: **108 cases** across state binding, policy binding, evidence capability, contradiction, approvals, independence, exceptions, revalidation, delegation, context trust, AI provenance and cross-domain (software, firmware, PCB) transitions.
file: `benchmarks/agilev-bench/README.md`
> | Live runtime / platform benchmark | A released runtime or agent platform was run against the corpus and scored. **None is published for v0.1.** |
file: `tools/run_agilev_bench.py`
>     """Metrics. A case missing from results counts as not executed (never as a pass)."""

### 8. technique: Change-aware evidence reuse: each evidence item declares what it depends on (source, policy, model, tool, environment); reuse after a change is admitted only when no declared dependency kind changed and coverage is complete
file: `docs/agile-v-runtime/10_CHANGE_AWARE_REVALIDATION.md`
> Evidence depends on more than the artifact it was produced against. A change to a dependency invalidates only the evidence that actually depends on it — but when dependency knowledge is incomplete, treat coverage as insufficient and widen revalidation rather than assume safety.
file: `contracts/semantics.py`
>     Admitted only when the assessment is schema-valid and conservative, the
>     item's own evaluation is UNCHANGED with complete coverage, the item
>     declares its invalidation dependencies, and none of the changed
>     dependency kinds is one the item declares (an UNCHANGED verdict that
>     contradicts a declared dependency is rejected, not trusted).

### 9. instance: Builder never verifies its own work, and verification runs against a frozen baseline the learning loop may only propose changes to (unmeasured)
file: `agile-v-core/SKILL.md`
> 7. **Frozen Baseline:** Once Prove begins, the requirements, acceptance criteria, risk classification, and policy that Verify checks are frozen for that decision (see `docs/agile-v-runtime/07_EVIDENCE_ADMISSION_CONTRACT.md`). Evolve may propose control/criteria changes; a proposal becomes effective only through an approved change request and a new baseline revision — never by editing the current cycle's criteria before Verify runs.

### 10. instance: Durable human-in-the-loop pauses: write a checkpoint with a resume token before ending the turn, and resume only from file state with a matching token (unmeasured)
file: `agile-v-core/SKILL.md`
> | 9 | Durable HITL | On Human Gate pause, append `CHECKPOINTS.md` row (PENDING + `resume_token`). Resume only from file state + matching token in `APPROVALS.md`/`STATE.md`. |
