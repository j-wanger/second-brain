---
repo: OpenHands__OpenHands
url: https://github.com/OpenHands/OpenHands
commit: 85dd5b5a0f2078822175f75cb73887bb0168e744
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/architecture.md, docs/DefenseClaw.md, src/api/agent-server-adapter.ts, src/utils/plan-file.ts, .agents/skills/verify-openhands/SKILL.md, .agents/skills/verify-openhands/references/backfills/evidence/2026-10-17/final/weekly-report.md]
---
Agent Canvas: a React/TypeScript control-center frontend that starts and monitors coding agents (OpenHands or any ACP agent) on local, remote and cloud agent-server backends. The agent loop itself lives in the separate software-agent-sdk repo; this repo shows how a client assembles agent specs and how the team runs coding agents on its own codebase.

## Items

### 1. technique: Inject the sandbox's reachable service URLs, written from the agent's point of view, into the system prompt suffix so the agent does not probe or guess ports
file: `src/api/agent-server-adapter.ts`
> * Shape of the runtime services info served by Agent Canvas backends in
> * `/server_info.runtime_services`. All URLs are written from the agent's point of
> * view, not the browser's. The block is rendered into the agent's system prompt
> * via `AgentContext.system_message_suffix` so the agent knows what's reachable
> * from inside its sandbox without having to probe.
file: `src/api/agent-server-adapter.ts`
> lines.push("<RUNTIME_SERVICES>");

### 2. technique: Planner sub-agent gets only glob, grep and a file editor bound to PLAN.md, a boundary block in its system prompt, no UI tools, and its own condenser (max_size 100, keep_first 6)
file: `src/api/agent-server-adapter.ts`
> tools: [
>         { name: "glob", params: {} },
>         { name: "grep", params: {} },
>         {
>           name: PLANNING_FILE_EDITOR_TOOL_NAME,
>           params: { plan_path: planPath },
>         },
>       ],
file: `src/api/agent-server-adapter.ts`
> condenser: {
>         kind: "LLMSummarizingCondenser",
>         llm: { ...llm, usage_id: "planning_condenser" },
>         max_size: 100,
>         keep_first: 6,
>       },
file: `src/utils/plan-file.ts`
> "You are a Planning Agent that can ONLY create plans - you CANNOT execute code or make changes.",
file: `src/api/agent-server-adapter.ts`
> // No Canvas UI client tool: the planner's only output is PLAN.md, which the
>     // Planner tab surfaces on its own via PlanningFileEditorObservation. Handing
>     // it the panel-control tool would only let it navigate the right-side panel
>     // away from the plan the user is reading.

### 3. instance: Implementer agents may not edit the verification spec (feature maps, expected results, drivers); verification maintenance happens in a separate PR and a separate agent context (unmeasured)
file: `AGENTS.md`
> Implementor agents must use `.agents/skills/verify-*/` as read-only verification tools. Do not update their feature maps, expected results, known-bug recipes, drivers, or fixtures while implementing a product change. This separation applies even when an issue's acceptance criteria ask for verification-skill updates. Report a mismatch or missing coverage instead of changing the specification to match the implementation.
file: `AGENTS.md`
> Verification-skill maintenance belongs in a separate PR and a separate agent context.

### 4. instance: Agent verification rules: setup helpers never count as proof, no mocked LLM responses to pass a live check, and a gap in the driving CLI is fixed in the shared harness rather than with a one-off script (unmeasured)
file: `.agents/skills/verify-openhands/SKILL.md`
> - **Arrange, don't fake.** `llm`, `fixture` and `api ... --write` exist to set up
>   preconditions (a configured profile, a git repo, a dummy secret). They never
>   count as proof that the UI path works; the map says which steps are UI proof.
>   Never intercept routes or add mock LLM responses to make a live check pass.
file: `.agents/skills/verify-openhands/SKILL.md`
> If a user path cannot be driven with the CLI, that is a **harness gap**: extend
> `scripts/control-openhands.mjs` (keep it executable, document the verb in
> `--help` and below), prove the new verb live, then write the recipe. Never work
> around a gap with an untracked one-off script the next agent cannot rerun.

### 5. instance: Contributor guidance is split into per-area skills so it loads only for relevant work, with AGENTS.md as a routing table (unmeasured)
file: `AGENTS.md`
> Detailed contributor knowledge is split into skills so it loads only for relevant work. Invoke every applicable skill before changing that area; cross-cutting changes may require several skills.
file: `AGENTS.md`
> The detailed rules live in each skill's `references/guide.md`; do not copy them back into this file.

### 6. instance: Fields and approvals reserved for humans: agents must not edit the PR `HUMAN:` section or grant themselves a dependency-age exception (unmeasured)
file: `AGENTS.md`
> The `HUMAN:` section in PR descriptions is reserved for human contributors only. AI agents must not add to, edit, move, or remove it. If validation fails because it is missing or empty, stop and ask the human user to update it in their own words.
file: `AGENTS.md`
> Agents must not grant themselves an
>   exception.

### 7. finding: An agent-run weekly verification pass over a 779-ID feature map recorded observations for 733 IDs: 633 pass-only, 88 existing-known failures, 4 newly filed product failures, 46 blocked-only
file: `.agents/skills/verify-openhands/references/backfills/evidence/2026-10-17/final/weekly-report.md`
> **733/779 IDs have a recorded observation:** 633 pass-only observations, 88 existing-known product failures, 4 newly filed product failures, 0 IDs classified unresolved, and 8 fix assertions. Separately: 46 blocked-only, 0 not-run-only and 0 unreconciled IDs. These are mutually exclusive reviewed categories, not complete passes for every branch of an observed ID.
file: `.agents/skills/verify-openhands/references/backfills/evidence/2026-10-17/final/weekly-report.md`
> **Latest 1554 recorded checks, original result labels kept separate:** pass 1157, fail 146, xfail 14, xpass 13, blocked 98, not-run 126. These count entry-point rows, not stable IDs. No fail is relabeled pass.
limits: one weekly run on a fork (snapshot 2026-10-17, SDK 1.55.1, automation 1.20.1); categories are "not complete passes for every branch of an observed ID"; capacity-blocked packaging and unavailable branches were not counted as passes; no comparison against a non-agent baseline.
