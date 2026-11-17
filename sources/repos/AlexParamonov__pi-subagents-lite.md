---
repo: AlexParamonov__pi-subagents-lite
url: https://github.com/AlexParamonov/pi-subagents-lite
commit: 1b5b062b0bbfc81eedd04df6be1b5d82afd06553
studied: 2026-11-16
files_read: [README.md, CONTEXT.md, AGENTS.md, CHANGELOG.md, tasks/lessons.md, src/registration.ts, src/prompt/prompts.ts, src/agents/agent-runner.ts, src/agents/stream-retry.ts, src/agents/watchdog.ts, src/agents/agent-status.ts, src/spawn/project-trust.ts, src/config/config-io.ts, src/ui/menu/menu-debug.ts]
---
A sub-agent extension for the pi coding agent: four tools (Agent, StopAgent, MessageAgent, AgentStatus) spawn child agents in isolated sessions with their own model, tools and prompt, foreground or background, with steering, continuation, concurrency limits, turn limits and a stuck-agent watchdog.

## Items

### 1. technique: "Stealth" tools: the sub-agent tools are registered with a one-character description to cut per-turn schema tokens, and usage is taught once through an on-demand "agent briefing" user message instead; agent-type descriptions in the schema are opt-in.
file: `src/registration.ts`
> const tool = {
> name: "Agent",
> label: "Agent",
> description: ".",
file: `CONTEXT.md`
> **Stealth tool**:
> A tool registered with a single-dot description but no promptSnippet or promptGuidelines. Usage is taught exclusively through the agent briefing.
file: `src/ui/menu/menu-debug.ts`
> getPiInstance().sendUserMessage(lines.join("\n"));
file: `CHANGELOG.md`
> Default behavior (name-only, minimal tokens) is unchanged;

### 2. technique: Two-stage turn limit for sub-agents: at max_turns the runner steers the agent with "wrap up, give your final answer now", and only after a further grace window (default 6 turns) hard-aborts it.
file: `src/agents/agent-runner.ts`
> if (!softLimitReached && turnCount >= maxTurns) {
> softLimitReached = true;
file: `src/agents/agent-runner.ts`
> .steer("You have reached your turn limit. Wrap up immediately — provide your final answer now.")
> .catch(() => {});
> } else if (softLimitReached && turnCount >= maxTurns + graceTurns) {
> aborted = true;
file: `src/config/config-io.ts`
> export const DEFAULT_GRACE_TURNS = 6;

### 3. technique: Sub-agent system prompts are ordered for KV-cache reuse: shared header, environment and AGENTS.md come first, the per-agent name tag and instructions after; inherit mode strips the parent's context, skills, date and cwd so they are not duplicated.
file: `src/prompt/prompts.ts`
> // active_agent goes AFTER shared prefix (header + env + context) for KV cache
> return `${basePrompt}${contextSuffix}\n${activeAgentTag}\n${agentInstructions}${extrasSuffix}`;
file: `src/prompt/prompts.ts`
> * Strip pi scaffolding sections from a parent system prompt: <project_context>,
> * the skills block, and Current date / Current working directory lines.
file: `README.md`
> - `replace` uses a minimal generic prompt plus the agent's instructions. Lowest cost and most isolated.

### 4. technique: A stuck-agent watchdog runs two independent clocks per sub-agent, one for any single tool call and one for no activity (tool events or streamed text), both defaulting to 45 minutes, and notifies the parent session when it kills an agent.
file: `src/config/config-io.ts`
> export const DEFAULT_WATCHDOG_TIMEOUT_MINUTES = 45;
file: `README.md`
> - `toolTimeoutMinutes`: a single tool call running longer than this stops the agent.
> - `idleTimeoutMinutes`: no activity (tool events or streamed response text) for this long stops the agent.
>
> The watchdog notifies the main session on a kill so it can act accordingly.

### 5. technique: The model-call retry classifier is widened to retry connection-level failures (socket reset, EOF, SSE parse errors), on the reasoning that a request that never reached the provider cannot double-execute work, plus one provider quota message that is often transient.
file: `src/agents/stream-retry.ts`
> // Connection-level failures are safe to retry: the request may never have reached
> // the provider, so replaying it cannot double-execute work.
file: `src/agents/stream-retry.ts`
> const QUOTA_ERROR_PATTERN = /allocated quota exceeded/i;

### 6. technique: Coordination traffic is kept out of context by tool text: the status tool tells the model not to poll because completions are pushed, and the child-side message tool forbids routine progress, passing test results and completion summaries; sub-agents cannot spawn sub-agents.
file: `src/agents/agent-status.ts`
> ? "Don't poll — you'll receive notifications when agents complete."
file: `src/registration.ts`
> ? "Using this tool ensures the child runs in the background so the parent can act while you continue. The parent can steer you in reply at your next turn. Send only actionable updates. Omit agent_id or pass null to message the parent; provide an ID to message another managed agent. Final responses, including blockers and questions, are delivered automatically. Do not send routine progress, successful test results, or completion summaries."
file: `README.md`
> Subagents cannot spawn further subagents.

### 7. technique: A sub-agent pointed at a different repository still runs, but if that repo is not trusted its project resources (settings, extensions, skills, prompts, system prompt files) are ignored, so a cloned repo cannot inject instructions into the child.
file: `src/spawn/project-trust.ts`
> * Cross-repo targets are gated by pi's existing trust framework, using pi's
> * exported building blocks only (never reimplemented, never reading trust.json
> * directly). Same-repo targets and targets without trust-requiring project
> * resources are never gated. An undecided target falls back to the global
> * `defaultProjectTrust` setting; anything other than "always" means untrusted.
file: `README.md`
> An untrusted target still spawns, but its project resources (`.pi/` settings, extensions, skills, prompts, themes, system prompt files, `.agents/skills`) are ignored, its `.pi/agents` types are not discovered, the extension's project config (`.pi/subagents-lite.json`) is not loaded, and pi surfaces a warning.
