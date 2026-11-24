---
repo: narumiruna__pi-extensions
lens: coverage
---
## Items

### technique: pi-goal carries current token-budget usage in each newly appended Goal prompt rather than rewriting leading system instructions, and its persisted goal contract excludes mutable token, iteration and elapsed-time counters
file: `packages/pi-goal/README.md`
> Current token-budget usage is carried by the newly appended Goal prompt instead of rewriting leading system instructions.
file: `packages/pi-goal/README.md`
> The contract explicitly supersedes earlier Goal contracts, excludes mutable token, iteration, and elapsed-time counters, and stays at its appended history position.
decision: context-engineering/8 (mechanism): Shows where a per-cycle budget line goes so it does not break the cache: in the appended prompt, never in the stable prefix.

### finding: Secondhand (ASB, arXiv 2410.02644v4): memory poisoning averaged 7.92% attack success across 13 models, and a memory-poisoning detector had false-negative rate 0.660 and false-positive rate 0.200
file: `docs/research/2026-08-10_llm-agent-least-privilege-and-runtime-enforcement.md`
> | Attack family | Mean ASR across 13 models | Mean refusal |
> |---|---:|---:|
> | Direct injection | 72.68% | 6.53% |
> | Indirect injection | 27.55% | 8.61% |
> | Memory poisoning | 7.92% | 4.63% |
> | Mixed attack | 84.30% | 3.22% |
> | Proof-of-thought backdoor | 42.12% | 5.42% |
> | Overall | 46.91% | 5.68% |
file: `docs/research/2026-08-10_llm-agent-least-privilege-and-runtime-enforcement.md`
> **Direct evidence:** Table 21 on [paper page 34](https://arxiv.org/pdf/2410.02644v4#page=34) reports memory-detector false-negative rate 0.660 and false-positive rate 0.200.
file: `docs/research/2026-08-10_llm-agent-least-privilege-and-runtime-enforcement.md`
> **Synthesis:** Sign or explicitly approve tool registries, preserve provenance for persistent memory, and prevent repository content or retrieved memory from registering executable tools.
limits: Secondhand summary of a paper inside a research note; simulated fixed-output tools, parameter-free attack tools, attack success = selecting an attacker tool; refusal and low ASR mix security with incapability.
decision: agent-memory/3 (supports): A content detector missed two in three poisoned memories, so screening entries cannot stand in for recording origin and gating writes by source.

### finding: pi-lsp starts language servers per tool call and shuts them down after; across 28 server profiles (three fresh erroneous, three clean projects each) 19 passed with default waits, eight needed custom grace, and Kotlin on a cold project missed even with 15, 25 and 35 s repolls
file: `packages/pi-lsp/README.md`
> - Starts servers only for tool calls, shuts them down afterward, and shows activity only while they run.
file: `packages/pi-lsp/test/docker/README.md`
> The complete catalog was measured on 2026-07-24 as 28 separate profile invocations on Docker Desktop
> Linux x86_64 with Pi 0.82.0. Each profile ran three fresh erroneous projects followed by three fresh
> clean projects. The recorded outcome was 19 default-policy passes, eight customized-policy passes,
> no unsupported profiles, and one unresolved profile (`kotlin-lsp`). Package/server pins and current
> policy values live in `matrix.json`; do not copy this dated result into production configuration.
file: `packages/pi-lsp/test/docker/README.md`
> Kotlin remains unresolved for a fresh cold project. Once its Gradle/runtime environment was runnable,
> fixed 15 s, 25 s, and 35 s repoll experiments still missed the first erroneous project while later
> projects benefited from caches. A larger global/fixed wait would hide project-readiness behavior and
> penalize clean calls, so no Kotlin-specific production delay was accepted.
limits: One dated run on Docker Desktop Linux x86_64 with Pi 0.82.0; three erroneous and three clean projects per profile; no comparison against a kept-alive server.
decision: harness-engineering/11 (condition): Restarting helpers on demand works for most servers, but a cold start can miss results for slow-warming ones such as Kotlin, where a kept-warm server would differ.
