---
repo: Agile-V__agile_v_skills
url: https://github.com/Agile-V/agile_v_skills
commit: 4bcc9172f7e00fa3f04bd249584d537a7dbe5600
studied: 2026-11-16
files_read: [README.md, PERFORMANCE.md, benchmarks/agilev-bench/README.md, agile-v-core/SKILL.md, agile-v-human-oversight/SKILL.md, docs/agile-v-runtime/05_AGENT_TOOL_AND_DELEGATION_CONTRACT.md, docs/agile-v-runtime/08_INDEPENDENCE_CLASSES.md, docs/agile-v-runtime/10_CHANGE_AWARE_REVALIDATION.md, docs/agile-v-runtime/16_CONTEXT_TRUST_CONTRACT.md, profiles/context-sources/tool-result.yaml, contracts/semantics.py, tools/run_agilev_bench.py, red-team-verifier/SKILL.md, docs/tutorials/independent-agent-verification.md, docs/agile-v-runtime/14_TRUSTED_ADMISSION_CONTEXT.md, docs/agile-v-runtime/07_EVIDENCE_ADMISSION_CONTRACT.md, docs/agile-v-runtime/13_SKILL_GRADUATION_POLICY.md, docs/agile-v-runtime/17_OPENTELEMETRY_CONTRACT.md, docs/agile-v-runtime/18_CAPABILITY_COMPOSITION.md, docs/agile-v-runtime/09_EXCEPTION_AND_WAIVER_CONTRACT.md, docs/agile-v-runtime/12_GOVERNANCE_CONVERSION.md, docs/agile-v-runtime/04_RISK_CLASSIFICATION.md, docs/agile-v-runtime/11_RISK_ASSESSMENT_V2.md, docs/agentic-ai-improvement-workflow.md, .github/agentic-ai-improvement-scan.md, docs/ai-influence-traceability.md, conformance/RUNTIME_STATUS.md, agile-v-aibom/SKILL.md, CLAUDE.md, docs/INSTALL_PROFILES.md, SKILL_ROUTING_GUIDE.md, skills/diff-evidence-agent/SKILL.md, skills/system-understanding-agent/tests/negative_cases.md, integrations/understand-anything/graph_assumptions.md, integrations/understand-anything/security_and_privacy.md, profiles/context-sources/peer-agent-message.yaml, profiles/context-sources/tool-description.yaml, agile-v-behavioral/SKILL.md, docs/COMPARISONS.md, examples/negative/README.md, logic-gatekeeper/SKILL.md, tools/build_agilev_bench.py, agile-v-pipeline/SKILL.md, tests/test_behavioral_contracts.py, schemas/AGILE_V_TELEMETRY_EVENT.schema.json]
deepened: 2026-11-16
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

### 11. technique: Evidence admission without the any-pass anti-pattern: any failing or erroring item supporting a claim blocks it, and a producer's self-declared established properties are trusted only up to its source adapter's declared capability.
file: `contracts/semantics.py`
>         if any(item["result"]["status"] in {"fail", "error"} for item in items):
>             return False
file: `contracts/semantics.py`
>     capability = set(adapter.get("may_establish", [])) - set(adapter.get("may_not_establish", []))
>     return claimed & capability
file: `docs/agile-v-runtime/07_EVIDENCE_ADMISSION_CONTRACT.md`
> `establishes_properties` is a producer *assertion*, not a fact. A unit-test adapter declaring `establishes_properties: [human_authority]` is structurally valid but must never be trusted: nothing about a unit test run can establish human authority.

### 12. idea: Evidence that an agent's work is done has ordered levels (present, structurally complete, sufficient, admissible); no level implies the next, and "unknown" never passes a gate.
file: `docs/agile-v-runtime/07_EVIDENCE_ADMISSION_CONTRACT.md`
> admissible -> sufficient -> structurally complete -> present
file: `docs/agile-v-runtime/07_EVIDENCE_ADMISSION_CONTRACT.md`
> - A claim is not a fact because an agent wrote it down.
> - Presence is not completeness; completeness is not sufficiency; sufficiency is not admissibility.
> - `unknown` never authorizes a gate.

### 13. technique: A WAIVED gate is accepted only when every unresolved item is covered by a current exception of type waiver or concession; missing evidence with no exception is BLOCKED, and identity, integrity and subject binding cannot be waived (the function docstring still lists residual-risk acceptance; the code set does not).
file: `contracts/semantics.py`
> NON_WAIVABLE_CONTROLS = {"GATE_INTEGRITY", "SUBJECT_BINDING", "UNKNOWN_IDENTITY", "RECEIPT_INTEGRITY"}
file: `contracts/semantics.py`
> WAIVER_PERMITTED_EXCEPTION_TYPES = {"waiver", "concession"}
file: `contracts/semantics.py`
>     unresolved = (set(claims["required"]) - set(claims["admitted"])) | set(claims["rejected"]) | set(claims["stale"])
file: `contracts/semantics.py`
>     return unresolved <= covered
file: `docs/agile-v-runtime/09_EXCEPTION_AND_WAIVER_CONTRACT.md`
> 2. **`WAIVED` never means "missing evidence, continue anyway."** `WAIVED` means: the criterion was not met (or not applicable in a way requiring a formal exception), and an authorized, scoped, time-bounded exception record exists. Missing evidence with no exception record is `BLOCKED`, not `WAIVED`.

### 14. idea: Turning recurring agent failures into controls: an agent may propose a control but never activate it for its own task; the approver is not the proposer; validate on held-out failure variants and valid tasks before activation; record a prompt change as a skill contract, not an enforced control.
file: `docs/agile-v-runtime/12_GOVERNANCE_CONVERSION.md`
> An agent MAY propose a governance conversion (a new or changed control). An agent MAY NOT make a safety, security, or compliance control effective for its own current task without an authorized, versioned change.
file: `docs/agile-v-runtime/12_GOVERNANCE_CONVERSION.md`
> 2. **Held-out validation before activation.** A candidate control must pass (a) a reproduction of the motivating failure and (b) representative *valid* tasks it must not block. Use held-out failure variants, not only the exact observed failure, so the control generalizes rather than pattern-matching one incident.
file: `docs/agile-v-runtime/12_GOVERNANCE_CONVERSION.md`
> 6. **Distinguish a mechanically enforced control from a prompt/instruction change.** Adding an instruction to a skill can be a useful compensating measure, but record it as `type: skill_contract` explicitly, not as if it were a `runtime`-enforced control
file: `docs/agile-v-runtime/12_GOVERNANCE_CONVERSION.md`
> 5. **Rollback is itself a governance change.** If a deployed control causes excessive false rejection, rolling it back requires the same authorized decision process as deploying it — an agent may not silently stop enforcing a control it finds inconvenient.

### 15. technique: Risk floors: deterministic triggers (production release, regulated scope) set a minimum level; scored risk dimensions may raise the level but a below-floor selection is rejected unless backed by an authorized exception.
file: `docs/agile-v-runtime/11_RISK_ASSESSMENT_V2.md`
> **Rule:** the dimension-based score MAY raise the selected level above the highest applicable floor. It MUST NOT be used to select a level below the highest applicable floor.
file: `contracts/semantics.py`
>     highest_floor = max(RISK_LEVEL_ORDER.index(f["minimum_level"]) for f in ra["floors"])

### 16. technique: AI run manifest per task records model, runtime, tool and skill with a confidence label; "verified" fails closed unless a trusted source profile can establish it, regexes reject captured reasoning and secrets, and diffs report confidence changes.
file: `contracts/semantics.py`
>     ``verified_<kind>_identity``. No registry v1 profile can, so ``verified``
>     fails closed today: a declaration is never promoted to verification.
file: `contracts/semantics.py`
> _REASONING_MARKERS = _re.compile(r"<\s*/?\s*(thinking|reasoning|scratchpad)\b|chain[-_ ]of[-_ ]thought\s*:", _re.I)
file: `agile-v-aibom/SKILL.md`
> 2. Mark each field with a confidence level: `declared | inferred | verified | unresolved`.
file: `contracts/semantics.py`
>     changes are reported too, so a declared->verified flip is never silent."""

### 17. technique: Agent telemetry privacy by schema: span attributes must sit in OpenTelemetry namespaces, attribute names matching reasoning/secret terms are rejected, and the default profile forbids prompt, completion, system-instruction and tool argument/result attributes; telemetry never counts as evidence.
file: `schemas/AGILE_V_TELEMETRY_EVENT.schema.json`
>           {"not": {"pattern": "(reasoning|chain_of_thought|thought|thinking|secret|password|credential|api_key|private_key|authorization)"}}
file: `schemas/AGILE_V_TELEMETRY_EVENT.schema.json`
>         "gen_ai.input.messages", "gen_ai.output.messages", "gen_ai.system_instructions",
>         "gen_ai.tool.call.arguments", "gen_ai.tool.call.result", "gen_ai.tool.definitions",
file: `docs/agile-v-runtime/17_OPENTELEMETRY_CONTRACT.md`
> **Telemetry is observability, never evidence admission:** a span saying `admitted` is not a Gate Receipt and cannot authorize a transition.

### 18. instance: Verifier-to-builder feedback protocol: report expected vs actual with one failure-taxonomy code, never suggest fixes, at most 3 attempts before escalation, and design tests from requirements only, never from implementation (unmeasured)
file: `red-team-verifier/SKILL.md`
> Every VER line and eval failure MUST include one **FT-CODE** (machine-readable). Map roughly: plan/skip steps -> `FT-PLAN` · bad tool args / disallowed tool -> `FT-TOOL` · wrong read of output -> `FT-MISP` · impossible request -> `FT-UNSUPPORT` · policy block -> `FT-POLICY` · infra/provider -> `FT-SYS`.
file: `red-team-verifier/SKILL.md`
> **To Build Agent:** Provide VER-XXXX record (including FT-CODE) + expected behavior (from REQ) + actual observed. Do NOT suggest fixes (Red Team Protocol). Max 3 attempts; then escalate.
file: `red-team-verifier/SKILL.md`
> 2. **Independent Test Design (when needed):** Read ONLY requirements; never implementation. Generate vectors from REQ, not code.

### 19. instance: Scope-creep control for coding agents: every changed line must trace to a requirement or change request, and after the build the actual diff is compared with the impact map predicted beforehand, with each unpredicted change justified (unmeasured)
file: `agile-v-behavioral/SKILL.md`
> **The Test:** Every changed line should trace directly to a REQ-XXXX or CR-XXXX. If not, revert it.
file: `skills/diff-evidence-agent/SKILL.md`
> For each changed file:
> 1. Check whether it was in the impact map.
> 2. If not, record as an unexpected change.
file: `skills/diff-evidence-agent/SKILL.md`
> - Do not mark all unexpected changes as acceptable without a specific justification.

### 20. finding: A separately written runtime evaluator matched the reference evaluator on 24 checks (23 identical positive/adversarial requests plus the manifest), comparing status and normalised reason-code sets; the skills suite reported 669 passed, 1 skipped.
file: `conformance/RUNTIME_STATUS.md`
> On 2026-09-14, `tests/test_runtime_conformance.py` passed **24 checks**:
> 23 identical serialized positive/adversarial requests plus the runtime manifest.
> The comparison checks status and normalized reason-code sets.
file: `conformance/RUNTIME_STATUS.md`
> **669 passed, 1 skipped**; the skip is live-agent prompt-injection behavior.
file: `conformance/RUNTIME_STATUS.md`
> Local subset equivalence does not establish legacy CLI/hook
> integration, real authentication, protected CI, or atomic transition authority.
limits: one local run on 2026-09-14 against an unreleased preview branch; the compatibility declaration stays `unverified`; the skipped test is the only live-agent (prompt-injection) case; skipped runs are stated not to be conformance.

### 21. technique: Regression tests for skill prose: pytest checks that normalised normative phrases (e.g. "do not verify your own work") stay in the SKILL.md files, and runs halt/route/approval decision tables against small Python models of the rule, not against a live agent.
file: `tests/test_behavioral_contracts.py`
> def test_build_test_and_verification_independence():
>     build = _normalized(_text("build-agent/SKILL.md"))
file: `tests/test_behavioral_contracts.py`
>     assert "design verification from requirements alone never from implementation" in designer
file: `tests/test_behavioral_contracts.py`
> def _approval_decision(facts: dict) -> str:
>     if facts.get("external_effect") == "none":
>         return "proceed"

### 22. instance: Skill maturity lifecycle: a draft skill must declare true, specific known limitations ("none" is not allowed), and a skill's own instructions may not declare it graduated; graduation needs an external review record (unmeasured)
file: `docs/agile-v-runtime/13_SKILL_GRADUATION_POLICY.md`
> `known_limitations` MUST be true statements about the current skill, not boilerplate reassurance
file: `docs/agile-v-runtime/13_SKILL_GRADUATION_POLICY.md`
> 3. A skill's own agent instructions may not assert its own graduation; only an external record (changelog entry + authorized review) constitutes graduation.
