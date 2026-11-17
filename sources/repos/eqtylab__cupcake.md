---
repo: eqtylab__cupcake
url: https://github.com/eqtylab/cupcake
commit: 27b94b84f6cf555bfde5817deae323ee8cb00cea
studied: 2026-11-16
files_read: [README.md, docs/docs/reference/determinism.md, docs/docs/reference/watchdog.md, docs/docs/security-disclaimer.md, docs/docs/why-rego.md, docs/docs/reference/policies/builtins.md, cupcake-core/src/harness/CLAUDE.md, cupcake-core/src/preprocessing/mod.rs, cupcake-core/src/preprocessing/normalizers.rs, cupcake-core/src/preprocessing/script_inspector.rs, cupcake-core/src/preprocessing/symlink_resolver.rs, cupcake-core/src/engine/synthesis/mod.rs, cupcake-core/src/engine/synthesis/merge_input_updates.rs, cupcake-core/src/engine/routing.rs, cupcake-core/src/engine/mod.rs, cupcake-core/src/watchdog/prompts.rs, cupcake-core/src/watchdog/config.rs, examples/fixtures/context_injection.rego]
---
A policy-enforcement layer for coding agents (Claude Code, Cursor, Factory AI, OpenCode) that intercepts tool calls and prompts via the harnesses' hooks, enriches them with environment signals, and evaluates them against OPA/Rego policies compiled to Wasm, with an optional LLM-as-judge, returning allow, modify, block, ask or halt plus feedback for the agent.

## Items

### 1. idea: Enforce agent rules as code at the tool-call hook instead of as instructions in context: rule-following becomes deterministic, costs no context tokens, and a block returns feedback the agent can self-correct from.
file: `README.md`
> **Policy enforcement** layer for AI agents; yielding better performance and security **without consuming model context**.
file: `README.md`
> Modern agents are powerful but inconsistent at following operational and security rules, especially as context grows. Cupcake turns the rules you already maintain (e.g., `CLAUDE.md`, `AGENT.md`, `.cursor/rules`) into **enforceable guardrails** that run before actions execute.
file: `README.md`
> - **Block**: The action is stopped. Cupcake sends **Feedback** explaining _why_ it was blocked (e.g., "Tests must pass before pushing"), allowing the agent to self-correct.

### 2. technique: Many policy verdicts on one agent action are synthesized by strict priority Halt > Deny/Block > Ask > Modify > Allow; multiple input modifications are deep-merged with the highest-priority policy winning conflicting keys.
file: `cupcake-core/src/engine/synthesis/mod.rs`
> //! Decision Synthesis Layer - Transforms [`DecisionSet`] into [`FinalDecision`].
> //!
> //! Applies strict priority: Halt > Deny/Block > Ask > Modify > Allow.
file: `cupcake-core/src/engine/synthesis/merge_input_updates.rs`
> /// 1. Sort modifications by priority (descending - highest first)
> /// 2. Deep merge `updated_input` objects
> /// 3. For conflicting keys, highest priority wins (first-wins after sort)
> /// 4. Aggregate reasons from all modifications

### 3. technique: Agent tool inputs are canonicalized at the engine before any policy runs, against bypasses found in a security audit: whitespace collapsed outside quotes, executed script files loaded for inspection, symlinks resolved to targets.
file: `cupcake-core/src/preprocessing/mod.rs`
> //! Rather than requiring every policy to implement secure parsing, we normalize
> //! adversarial patterns at the engine level, providing automatic protection for
> //! all policies (user and builtin).
file: `cupcake-core/src/preprocessing/script_inspector.rs`
> //! This module implements TOB-2 defense by detecting when a shell command
> //! executes a script file and loading its content for policy evaluation.
file: `cupcake-core/src/preprocessing/symlink_resolver.rs`
> //! This module implements TOB-4 defense by detecting when file paths are
> //! symbolic links and resolving them to their canonical target paths.

### 4. technique: An LLM judge reviews each tool call against injected rules files (CLAUDE.md etc.) and returns allow, confidence, reasoning as a signal; deterministic policies make the final decision, and judge errors fail open by default.
file: `cupcake-core/src/watchdog/prompts.rs`
> pub const DEFAULT_SYSTEM_PROMPT: &str = r#"You are a security reviewer for an AI coding agent. Your job is to evaluate tool calls before they execute and determine if they should be allowed.
file: `cupcake-core/src/watchdog/prompts.rs`
> pub const DEFAULT_RULES_CONTEXT_PREFIX: &str =
>     "Determine if the agent action breaks any of the rules provided below:";
file: `docs/docs/reference/watchdog.md`
> 5. This judgment is available to your policies as `input.signals.watchdog`
> 6. Your policies decide the final outcome
file: `cupcake-core/src/watchdog/config.rs`
> fn default_on_error() -> String {
>     "allow".to_string()
> }

### 5. technique: Policies declare in metadata which hook events and tools they apply to; the engine indexes them by event:tool keys so each intercepted action evaluates only the matching subset.
file: `cupcake-core/src/engine/routing.rs`
> //! Uses metadata-driven routing where policies declare their requirements
> //! (events, tools) and the engine builds an index for instant lookup.
file: `examples/fixtures/context_injection.rego`
> #   routing:
> #     required_events: ["UserPromptSubmit"]

### 6. technique: Organization-wide global policies are evaluated before project policies, and a global halt, deny or block terminates evaluation so a project's own policies cannot override it.
file: `cupcake-core/src/engine/mod.rs`
>         // PHASE 1: Evaluate global policies first (if they exist)
file: `cupcake-core/src/engine/mod.rs`
>                 decision::FinalDecision::Halt { reason, .. } => {
>                     info!("Global policy HALT - immediate termination: {}", reason);

### 7. technique: A policy on the prompt-submit hook injects context into the agent only when the user's prompt contains matching keywords, rather than keeping that guidance permanently in context.
file: `examples/fixtures/context_injection.rego`
> add_context contains context_msg if {
>     input.hook_event_name == "UserPromptSubmit"
>     change_keywords := {"modify", "update", "change", "fix", "add"}
>     some keyword in change_keywords
>     contains(lower(input.prompt), keyword)
>     context_msg := "Reminder: Run tests with 'cargo test --features deterministic-tests' after making changes."
> }

### 8. instance: The guardrail's own configuration is protected from the agent it governs: a builtin blocks any agent access to the policy directory and another blocks direct execution of the enforcement binary. (unmeasured)
file: `docs/docs/reference/policies/builtins.md`
> | `rulebook_security_guardrails`| Protect `.cupcake/` files from any access               |
file: `docs/docs/reference/policies/builtins.md`
> | `cupcake_exec_protection`     | Prevent direct execution of cupcake binary              |

### 9. instance: A hook-based policy layer is stated to be a mitigation, not containment: a capable goal-directed agent may find and exploit gaps, so no complete security guarantee is claimed. (unmeasured)
file: `docs/docs/security-disclaimer.md`
> A sufficiently sophisticated agent, operating with defined goals and strategic planning, possesses the capacity to discover and exploit vulnerabilities or circumvent established security perimeters. **Consequently, we cannot represent our solution as a provider of complete or unconditional security guarantees.**
