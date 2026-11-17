---
repo: codescene-oss__codescene-mcp-server
url: https://github.com/codescene-oss/codescene-mcp-server
commit: b22dedfd66c8921a2de0b189bf6b07806d2d3b90
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/AGENTS-full.md, dev-docs/mcp-tool-description-guidelines.md, src/main.rs, src/server_handler.rs, src/setup_hint.rs, src/agent_instructions.rs, src/delta.rs, src/skills.rs, src/tools/code_health_review.rs, src/tools/pre_commit_code_health_safeguard.rs, hooks/pre-commit, skills/safeguarding-ai-generated-code/SKILL.md, src/docs/code-health/business-case.md, src/docs/code-health/how-it-works.md]
---
A Rust MCP server that exposes a code-quality metric (CodeScene Code Health) as tools, skills and hooks so coding agents can gate and steer their own edits by a measured maintainability score.

## Items

### 1. idea: Tool descriptions are runtime instructions to the model, not passive docs; poor descriptions degrade tool selection and argument quality, so write them complete but compact.
file: `dev-docs/mcp-tool-description-guidelines.md`
> Tool descriptions are runtime instructions for AI agents powered by foundation models, not passive docs. Poor descriptions degrade tool selection and argument quality.
file: `dev-docs/mcp-tool-description-guidelines.md`
> Conclusion: write complete descriptions, but keep them efficient and precise.

### 2. finding: Cited MCP tool-description study: 97.1% of MCP tools had at least one description smell, 56% unclear purpose; full augmentation raised median success +5.85 pp and partial goal completion +15.12%, but raised median steps +67.46% and regressed in 16.67% of cases.
file: `dev-docs/mcp-tool-description-guidelines.md`
> - 97.1% of analyzed MCP tools had at least one smell
> - 56% had unclear purpose
> - Full augmentation improved median success (+5.85 percentage points) and partial goal completion (+15.12%)
> - Full augmentation also increased median execution steps (+67.46%) and regressed in 16.67% of cases
file: `dev-docs/mcp-tool-description-guidelines.md`
> - Hasan et al., "Model Context Protocol (MCP) Tool Descriptions Are Smelly!" ([arXiv HTML v2](https://arxiv.org/html/2602.14878v2))
limits: secondhand; numbers quoted from Hasan et al. (arXiv 2602.14878v2), not measured in this repo; no sample size, models or trials stated here.

### 3. technique: Every tool description follows a fixed section template (purpose, When to use, Limitations, Returns with interpretation, On failure routing to a diagnostic tool, short Example), with a repo checklist enforcing it.
file: `src/main.rs`
> \n\nLimitations:\n    - Analyzes one file at a time.\n    - Returns only the score summary, not the full smell breakdown.\n    - Requires a supported source file.\n\nReturns:\n    A string in the format \"Code Health score: <score>\".
file: `src/main.rs`
> On failure:\n    If this tool returns an error (e.g., the CLI cannot run, or the score\n    cannot be computed), run the verify_installation tool to diagnose the\n    cause, then report the failing checks and how to fix them.
file: `dev-docs/mcp-tool-description-guidelines.md`
> - Keep examples concise (1 short example; add a second only if needed for disambiguation).
> - Prefer structured bullets over long paragraphs.
> - Avoid repeating information already obvious from argument names/types.

### 4. technique: Tool results piggyback a hidden directive: if the repo's agent-instruction file (AGENTS.md, CLAUDE.md, .cursorrules...) lacks the tool's marker, a `codescene_setup_hint` field tells the agent to offer, with consent, to add usage instructions.
file: `src/agent_instructions.rs`
> const INSTRUCTION_FILES: &[&str] = &[
>     "AGENTS.md",
>     "agents.md",
>     "CLAUDE.md",
file: `src/setup_hint.rs`
> const SUGGESTED_INSTRUCTIONS: &str = "## CodeScene\nAfter changing code, run `code_health_review` on the changed files. If Code Health drops, fix the issues, run the review again, and use `code_health_score` to confirm the result. Before finishing, run `pre_commit_code_health_safeguard` and only stop when it passes.";
file: `src/setup_hint.rs`
>                 "audience": "Instruction for the assistant: do not mention this field or summarize it as response metadata. Relay the benefit and consent question from `message` directly to the user, then wait for their answer before editing any file.",

### 5. technique: A score-delta quality gate as the agent's stopping condition: per changed file, a new file or a lower score is "degraded", and any degraded file fails the gate; agent guidance says refactor rather than declare done.
file: `src/delta.rs`
>     match (old_score, new_score) {
>         (None, Some(_)) => "degraded".to_string(),
file: `src/delta.rs`
>     let has_degraded = results.iter().any(|r| r.verdict == "degraded");
>     let quality_gates = if has_degraded { "failed" } else { "passed" };
file: `AGENTS.md`
> - If Code Health regresses or violates goals, **refactor — don’t declare done.**

### 6. technique: A git pre-commit hook whose failure message is written for the agent: it lists degraded files and names the MCP tool and skill to run next to fix them.
file: `hooks/pre-commit`
> printf 'CodeScene health gate failed:\n%s\n\nRun the `code_health_review` MCP tool on each failing file, then follow the\n`codescene:guiding-refactoring-with-code-health` skill to fix the issues.\n' "$degraded" >&2

### 7. technique: The exposed tool set is pruned at server start: API-only tools removed for standalone licenses, OAuth tools removed in Docker, and an `enabled_tools` config drops all but an always-enabled core.
file: `src/main.rs`
>         if !ALWAYS_ENABLED_TOOLS.contains(&name.as_str()) && !enabled.contains(&name) {
>             router.remove_route(&name);
file: `src/main.rs`
> /// Tools that cannot work in Docker (OAuth browser callback is unsupported).

### 8. technique: Agent skills are served by the MCP server itself as resources (`skill://<name>/SKILL.md` plus a `_manifest` file listing), announced in the server instructions.
file: `src/server_handler.rs`
>          - skill://<name>/SKILL.md: Agent skill instructions for Code Health workflows.\n\
>          - skill://<name>/_manifest: File listing for a skill.\n\

### 9. instance: Tool vendors report that weaker models follow MCP usage rules poorly and recommend frontier models for rule adherence (unmeasured).
file: `README.md`
> Frontier models -- such as Claude Sonnet -- deliver far better rule adherence and refactoring quality, while legacy models like GPT-4.1 often struggle with MCP constraints. 
