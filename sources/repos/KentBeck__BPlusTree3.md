---
repo: KentBeck__BPlusTree3
url: https://github.com/KentBeck/BPlusTree3
commit: ca80e4d85a99cd0af2effe717f709d43e80403bc
studied: 2026-11-16
files_read: [README.md, agent.md, .claude/system_prompt_additions.md, .claude/settings.local.json, commits.txt, test_coverage_analysis.md, analyze_programming_time.py, docs/adr/ADR-003-compressed-node-limitations.md]
---
A B+ tree library in Rust and Python developed with coding agents (Claude Code, Codex); its agent angle is the standing instruction files kept for those agents, not the data structure.

## Items

### 1. instance: Failures found in a code review of agent-written code are turned into a standing system-prompt addition (no panics, no unwrap, tests first, invariant checks, review checkpoints) meant to stop the same class of defect recurring. (unmeasured)
file: `.claude/system_prompt_additions.md`
> This system prompt addition should prevent the types of critical issues identified in the code review by establishing clear quality standards, testing requirements, and architectural principles that must be followed for all code.
file: `.claude/system_prompt_additions.md`
> Before marking any code complete, verify:

### 2. instance: A short repo conventions file for the agent names the exact benchmark and test commands to run for a given kind of change and the hygiene steps before commit, rather than general advice. (unmeasured)
file: `agent.md`
> - Benchmarks to run for delete changes
>   - `cd rust && cargo bench --bench comparison deletion`
>   - `cd rust && cargo run --release --bin large_delete_benchmark`
file: `agent.md`
> - Hygiene before commit
>   - Always remove dead code introduced by refactors.
>   - Delete code as soon as it is dead.
