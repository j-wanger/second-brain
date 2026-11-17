---
repo: fallow-rs__fallow
url: https://github.com/fallow-rs/fallow
commit: 26feba91e8bc0980b3bd97093017759f7be0164c
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .agents/README.md, .agents/rules/team-assembly.md, .agents/agents/user-panel.md, docs/security-agent-verification.md, docs/development/task-context-map.md, docs/development/knowledge-architecture.md, docs/development/ai-tooling.md, scripts/generate-agent-adapters.mjs, scripts/check-knowledge-architecture.mjs, crates/types/src/output.rs, crates/cli/src/setup_hooks.rs, crates/cli/src/security.rs]
---
A Rust static analyzer for TypeScript/JavaScript codebases (unused code, duplication, complexity, architecture, security candidates) with CLI, MCP server and agent hooks, plus an elaborate multi-host agent setup for its own maintainers.

## Items

### 1. technique: Every JSON report carries next_steps: read-only, placeholder-free commands an agent can run verbatim, because telemetry showed agents act on output in front of them, not reference docs
file: `crates/types/src/output.rs`
> /// `next_steps` exists to point agents and humans sideways to fallow's adjacent
> /// verification capabilities (trace, complexity breakdown, audit, workspace
> /// scoping) that telemetry shows agents rarely discover, because they act on the
> /// output in front of them rather than on reference docs.
file: `crates/types/src/output.rs`
> /// 1. **Read-only.** A `next_step` NEVER suggests `fallow fix` or any mutating
> ///    command. Fallow surfaces evidence and verification paths; deciding and
> ///    applying the remediation is the agent's job.
> /// 2. **Runnable, placeholder-free.** `command` is always runnable as-is. It
> ///    never contains an angle-bracket placeholder (`<...>`); finding-derived
> ///    values are filled in from a real, deterministically-selected finding, and
> ///    any environment- or user-specific value that cannot be made concrete lives
> ///    in `reason` instead. An agent can copy `command` and run it without edits.

### 2. technique: A PreToolUse hook intercepts the agent's git commit/push, runs the audit, blocks only on a fail verdict, and writes the audit JSON to stderr so the agent can fix and retry
file: `crates/cli/src/setup_hooks.rs`
> //! The gate intercepts the agent's Bash tool when the command is `git commit`
> //! or `git push`, runs `fallow audit --format json --quiet --explain`, and
> //! blocks only on `verdict: "fail"`. The audit JSON is written to stderr so
> //! the agent can read `_meta.docs` links and `actions`, fix the findings,
> //! and retry.

### 3. technique: Deterministic tool produces candidates, a separate LLM verifier with an aggressive-dismissal prompt returns schema-bound verdicts, and CI exits 2 if any candidate lacks a verdict
file: `docs/security-agent-verification.md`
> Fallow is a deterministic candidate producer, not a vulnerability oracle.
> Use only the supplied candidate, trace, attack-surface entry, and source windows.
> Do not assume data flow beyond the provided code.
file: `docs/security-agent-verification.md`
> The verifier verdict is downstream state and must not be written back into fallow JSON.
file: `crates/cli/src/security.rs`
>     if opts.require_verdict_for_each_candidate && output.summary.unverdicted > 0 {
>         return emit_error(
>             &format!(
>                 "Verifier verdict file is missing verdicts for {} candidate{}.",
>                 output.summary.unverdicted,
>                 crate::report::plural(output.summary.unverdicted)
>             ),
>             2,

### 4. technique: Skills and reviewer agents are authored once in a host-neutral tree; per-host adapters are generated with a do-not-edit marker and a CI check mode rejects drift
file: `scripts/generate-agent-adapters.mjs`
>  * Codex and other Agent Skills clients consume `.agents/skills` and
>  * `.agents/agents` directly. Claude receives byte-stable generated copies
>  * under `.claude/skills` and `.claude/agents`.
file: `docs/development/ai-tooling.md`
> The generator owns the Claude adapter bytes and marks them as generated.
> Hand-edit the canonical `.agents/skills` or `.agents/agents` source, regenerate,
> then commit both surfaces. CI runs check mode and rejects drift.

### 5. instance: Layered agent context: a short always-loaded router, a task-to-references map that loads a bounded set of docs per task, and auto-loaded rules limited to high-value constraints (unmeasured)
file: `docs/development/knowledge-architecture.md`
> 1. Root routers tell an agent where to start.
> 2. The [task context map](task-context-map.md) selects a bounded set of durable
>    references.
file: `docs/development/knowledge-architecture.md`
> Auto-loaded routers and rules must contain only high-value constraints and
> routing. Stable explanations belong here so they are read on demand and shared
> by every host.
file: `docs/development/task-context-map.md`
> Use live command help and generated contracts for volatile CLI details. Do not
> copy full flag or tool catalogues into root routers.

### 6. instance: The agent guide defines "done" as externally verifiable state (merged, CI green on the merged commit, follow-ups filed as issues), not a note or an open PR (unmeasured)
file: `AGENTS.md`
> - every pull request of the objective is merged to `main`, and the CI of the
>   merged commit is complete and green (armed auto-merge is not enough);
file: `AGENTS.md`
> A note in `.plans/`, in `/tmp`, or in the chat report does not track a
> follow-up. An open pull request is not done. This is also true while CI runs.

### 7. instance: Multi-agent review assigns disjoint scopes and lets a demonstrated defect override approval votes; a persona-panel reviewer is told to surface disagreement between personas (unmeasured)
file: `.agents/rules/team-assembly.md`
> Assign disjoint review scopes, including downstream consumers for cross-crate
> changes. Collect concrete findings with evidence and resolve blockers before
> merging. Approval votes do not outweigh a demonstrated defect.
file: `.agents/agents/user-panel.md`
> 3. **Be honest and divergent** — Not everyone will agree. Surface genuine tensions (e.g., Priya wants verbose explanations, Sarah wants minimal output). That tension IS the insight.
