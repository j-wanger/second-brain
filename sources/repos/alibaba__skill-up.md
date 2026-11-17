---
repo: alibaba__skill-up
url: https://github.com/alibaba/skill-up
commit: 2405922dcdfbda543c3417367feea9f174d34503
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, skills/skill-upper/SKILL.md, docs/guide/writing-evals.md, docs/design/multi-judge.md, docs/design/skill-observation-feedback-loop.md, proposals/0002-agent-judge-specific-skill.md, proposals/0003-per-case-mocked-mcp-responses.md, proposals/0004-agent-judge-context-delivery.md, internal/judge/agent_judge.go, internal/judge/context_materializer.go, internal/judge/aggregation.go, internal/evaluator/plan.go, e2e/testdata/trigger-detection/README.md]
---
A Go CLI that evaluates Agent Skills, coding agents and workspaces from declarative YAML cases (rule, script and LLM-agent judges, multi-turn user simulation, mocked MCP servers, with/without-Skill baselines), plus a Skill that drives an evidence-gated loop for improving Skills from eval failures.

## Items

### 1. technique: The agent judge must return, per criterion ID, pass/fail plus a non-empty evidence array and a failures array; code rejects verdicts with missing or empty evidence instead of trusting the judge.
file: `internal/judge/agent_judge.go`
> 	sb.WriteString("You MUST NOT pass a criterion without specific evidence.\n")
file: `internal/judge/agent_judge.go`
> 	if len(result.Evidence) == 0 {
> 		return CriterionResult{}, fmt.Errorf("agent_judge: criterion %q has empty evidence", result.CriterionID)
> 	}

### 2. technique: When the judge's output fails validation, it is retried once with a correction prompt carrying the validation error and the same strict output contract; the output rules sit at the end of the prompt, where an agentic judge is likeliest to honor them after tool use.
file: `internal/judge/agent_judge.go`
> 	sb.WriteString("Your previous response failed the program-owned output contract. Correct the response using the same evaluation, then re-emit it so that it satisfies the contract below.\n\n")
file: `internal/judge/agent_judge.go`
> // retry. The rules below therefore forbid any text around the JSON and are
> // emitted near the end of the prompt, where an agentic judge is most likely to
> // honor them after its tool-using turns.
file: `internal/judge/agent_judge.go`
> 	logging.WarnContextf(ctx, "agent_judge output failed validation; retrying once with correction guidance: %v", validationErr)

### 3. technique: Judge context is materialized to files rather than inlined: the prompt lists each material (transcript, diff, final message) with mode, path and size, inline excerpts are truncated (default cap 64 KiB) with a pointer to the full file, and a manifest records truncation.
file: `internal/judge/context_materializer.go`
> 	defaultJudgeContextMaxBytes = 64 * 1024
file: `internal/judge/agent_judge.go`
> 	sb.WriteString("Read files from this table as needed to evaluate the criteria. Evidence must be traceable to the listed material keys or inline excerpts.\n\n")
file: `internal/judge/agent_judge.go`
> 			notes = "inline excerpt truncated; full text is at path"
file: `proposals/0004-agent-judge-context-delivery.md`
> skill-up's `agent_judge` currently inlines the full agent `transcript`, `final_message`, and `workspace_diff` into a single judge prompt string, then passes that string to Agent Engines such as Claude Code through `bash -c 'claude -p "<entire prompt>"'`. Long-running cases with many tool calls and large workspace diffs can exceed the OS `ARG_MAX` limit and fail with `fork/exec /usr/bin/bash: argument list too long`.

### 4. technique: Long grading rubrics are packaged as judge-only Skills installed through the engine's native Skill mechanism (so they load progressively, not concatenated into the prompt), kept out of the evaluated agent, and the judge prompt mandates loading them before grading.
file: `proposals/0002-agent-judge-specific-skill.md`
> 6. **Progressive loading is the point**: the goal is not to concatenate `SKILL.md`, `references/`, and `assets/` into the judge prompt. The goal is to rely on the Agent's own Skill discovery, selection, and on-demand loading behavior so long rubrics enter context only when needed.
file: `proposals/0002-agent-judge-specific-skill.md`
> 5. **Isolation matters**: judge helper Skills must not leak into the run agent, especially in benchmark mode where they would pollute the measured capability.
file: `internal/judge/agent_judge.go`
> 	sb.WriteString("Before evaluating the case, you MUST invoke the Skill tool for EACH installed judge Skill below using its callable skill name and read the full Skill body. ")
> 	sb.WriteString("Do not grade the case until you have loaded every listed judge Skill. ")

### 5. technique: Multiple independent judges grade one agent run: deterministic expect gates run first and skip all judges on failure, each agent judge gets a fresh session, and the case passes only if every judge passes (ERROR/SKIP outrank FAIL).
file: `docs/design/multi-judge.md`
> 2. Execute the evaluated Agent and run `expect` gates. A failed gate skips all
>    members and produces a failed case with gate evidence.
> 3. Run each member sequentially in the same case runtime. Each Agent judge starts
>    a fresh session using the original transcript and execution metadata rather
>    than resuming the evaluated Agent or a sibling judge.
file: `internal/judge/aggregation.go`
> // AllRequiredAggregator passes only when every member passes. ERROR or SKIP
> // takes precedence over FAIL; each member contributes one compatibility assertion.
file: `docs/design/multi-judge.md`
> Run the evaluated agent once, then preserve an independent verdict for each named
> judge. A script failure must remain visible even if semantic review passes. Extra
> Agent criteria must not silently increase that judge's weight in the case verdict.

### 6. instance: Judges share the agent's runtime filesystem, so a judge's writes can affect later judges; the design states separate verdicts and sessions do not imply filesystem isolation. (unmeasured)
file: `docs/design/multi-judge.md`
> filesystem is shared: a judge's writes, installed Skills and external side effects
> can affect later members. Use read-only checks when judges must see unchanged
> output; separate verdicts and sessions do not imply filesystem isolation.

### 7. technique: Benchmark mode runs every case twice, with the Skill installed and with it removed, to measure the Skill's pass-rate uplift and time/token deltas; it doubles wall time and token spend.
file: `internal/evaluator/plan.go`
> 	// ConfigurationWithoutSkill executes a case without the evaluated skill.
> 	ConfigurationWithoutSkill = "without_skill"
file: `docs/guide/writing-evals.md`
> 1. **with_skill** — Skill installed (treatment)
> 2. **without_skill** — Skill removed (baseline)
> 
> The diff highlights the value the Skill adds (pass-rate uplift, time/token deltas).

### 8. instance: Prefer deterministic checks (expect, rule-based) and reserve LLM-agent judges for assertions that truly need semantic understanding, because they cost extra tokens. (unmeasured)
file: `docs/guide/writing-evals.md`
> > **Cost note:** `agent_judge` consumes additional tokens. Prefer `expect` or `rule_based` for deterministic checks and reserve `agent_judge` for assertions that genuinely require semantic understanding.

### 9. idea: Accept a change to an agent's instructions only on controlled comparative evidence: same engine, model, inputs and judges for original and candidate, repeated runs for flaky outcomes, full-suite regression; one PASS or a higher aggregate is not proof, and keeping the original is valid.
file: `skills/skill-upper/SKILL.md`
> 4. Compare the original and candidate on the affected cases with the same engine,
>    model, environment, inputs, and judges. Reuse existing runs only when those
>    conditions match.
file: `skills/skill-upper/SKILL.md`
> 5. Run the full eval suite for a promising candidate. Accept it only when the
>    evidence supports the intended improvement without regressions in important
>    existing behaviors. Inspect runtime, token usage, and execution errors where
>    available. A single PASS, a higher aggregate score, or a preferred-looking
>    answer alone does not establish a reliable improvement.
> 6. Revert unsupported changes or report uncertainty; keeping the original is a
>    valid outcome.

### 10. instance: Diagnose an eval failure before fixing it: separate a defect in the agent's instructions from an invalid eval, an infrastructure error and an uncertain outcome, and add nearby counterexamples so a fix is not tailored to one prompt. (unmeasured)
file: `skills/skill-upper/SKILL.md`
> 1. Diagnose failures from `result.json`, `grading.json`, transcripts, and produced
>    artifacts. Distinguish a Skill defect from an invalid eval, execution or
>    infrastructure error, and an uncertain outcome.
file: `skills/skill-upper/SKILL.md`
>    suite. Add regression coverage and nearby counterexamples where needed to
>    distinguish a reusable fix from a rule tailored to one prompt.

### 11. instance: Real usage feeds the eval suite: host hooks capture Skill interactions only with explicit or instrumented attribution (inferred is rejected), redact credentials, and turn an observation into a candidate regression case only after explicit user approval. (unmeasured)
file: `docs/design/skill-observation-feedback-loop.md`
> Only explicit and instrumented attribution can produce a stored observation. Generic tool activity is not captured.
file: `docs/design/skill-observation-feedback-loop.md`
> New observations start as `candidate`. The plugin bundles the canonical `skill-upper` Skill to guide capture, listing, inspection, preview, approval, case creation, validation, and any separately requested evolution loop.
file: `docs/design/skill-observation-feedback-loop.md`
> The generated case is deliberately a candidate: a maintainer must add concrete expectations before using it as a release gate.

### 12. instance: Multi-turn agent evals use a simulated user driven by a hidden scenario the agent never sees, with its own model connection, while a separate judge grades the full dialogue against explicit criteria. (unmeasured)
file: `README.md`
> The hidden answer belongs to the simulator's scenario, not the player's prompt.
file: `README.md`
> | Simulated user | `user_simulator.provider`, `protocol`, `model` | Uses its own model connection to generate replies from the scenario and history; does not select an Agent CLI engine |

### 13. instance: Tool-result-driven agent branches are tested with mocked MCP servers whose canned responses can be overridden per case under the same server and tool names, isolated across parallel cases (proposal status: draft). (unmeasured)
file: `proposals/0003-per-case-mocked-mcp-responses.md`
> This proposal adds case-level MCP override support. A case may declare `mcp.servers`, and servers are merged by `name` with case-level entries replacing eval-level entries. The MVP focuses on mocked MCP response overrides, preserves existing eval-level behavior, and ensures parallel cases receive isolated mock fixtures.

### 14. instance: Changing the scorer changes the benchmark: the changelog warns that corrected expect-gate and rule-based scoring can lower scores for unchanged inputs, so results across tool versions are not directly comparable. (unmeasured)
file: `CHANGELOG.md`
> - Corrected expect-gate and rule-based scoring can lower benchmark scores for
>   unchanged evaluation inputs compared with earlier releases. Account for this
>   scoring change when comparing results across versions.
