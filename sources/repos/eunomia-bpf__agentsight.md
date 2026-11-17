---
repo: eunomia-bpf__agentsight
url: https://github.com/eunomia-bpf/agentsight
commit: c1574366122a90c451bca6a84713e28813ab95e2
studied: 2026-11-16
files_read: [README.md, docs/agentpprof.md, docs/experiment/README.md, docs/experiment/openclaw.md, docs/experiment/claude-code-analysis.md, docs/design/agent-behavior-analysis-skills.md, docs/design/academic-positioning-discussion.md, skills/evolve-agent-skills/SKILL.md, skills/evolve-agent-skills/references/promotion-protocol.md, skills/agent-interaction-insights/SKILL.md, skills/agent-interaction-insights/references/friction-taxonomy.md, bpf/sslsniff.c, ext/pprof/src/tagger.rs]
---
eBPF-based observability tool for AI coding agents that captures plaintext LLM traffic at TLS calls plus process, file and network effects from outside the agent, with semantic flamegraph profiling of agent sessions and a set of skills for turning trajectories into instruction/skill improvements.

## Items

### 1. idea: Agent observability should come from outside the agent process, because self-reported logs and traces are controlled by the entity being observed and miss subprocess and file effects
file: `README.md`
> | **Agent-Controlled Logs** | ❌ Logs can be incomplete, disabled, or modified | ✅ Kernel-level events independent of app logging |
file: `docs/design/academic-positioning-discussion.md`
> 3. **Observability must come from outside the system being observed** — 被观测实体能生成任意文本（包括"我没干那个"），自报 trace 不可信。Saltzer-Schroeder 1975 的 reference monitor tamperproof 原则在 agent 时代复活。

### 2. technique: Capture agent-to-LLM traffic in plaintext via eBPF uprobes on SSL_read/SSL_write; for stripped, statically linked runtimes (Bun/BoringSSL) locate the functions by byte-prologue pattern search and attach by offset
file: `bpf/sslsniff.c`
> static struct boringssl_offsets find_boringssl_offsets(const char *binary_path) {
file: `bpf/sslsniff.c`
> 	/* BoringSSL SSL_read prologue (19 bytes) */
file: `bpf/sslsniff.c`
> 				struct boringssl_offsets offsets = find_boringssl_offsets(env.extra_lib);
> 				if (offsets.found) {
> 					fprintf(stderr, "%s detected in %s. Attaching by offset...\n",
> 							offsets.source, env.extra_lib);
> 					err = attach_openssl_by_offset(obj, env.extra_lib, &offsets);

### 3. finding: System-level tracing of agents costs less than 3% CPU overhead
file: `README.md`
> A: Our evaluation reports less than 3% CPU overhead for typical traced agent workloads.
limits: none stated (no workload, agent, sample size or hardware given in the README; "typical traced agent workloads" only)

### 4. idea: To see where agent budget goes, aggregate traces into flamegraphs whose frames are semantic labels (task, phase, action, object) and whose width is tokens, time or operations, instead of timelines of individual spans
file: `docs/agentpprof.md`
> `agentpprof` restores aggregation by introducing **semantic tagging**: mapping
> free-form prompts to short, stable labels like `debug`, `review`, `paper`, or
> `misc`. Once tagged, prompts behave like function names, and repeated activities
> merge, and the flamegraph becomes readable.
file: `docs/agentpprof.md`
> | **Stack meaning** | Function call chain | task → skill → phase → action → object causal chain |

### 5. technique: Semantic tags come from a local LLM forced by grammar to one lowercase word (temperature 0, max_tokens 8), cached by a hash of model, grammar and fragment, retried once with the invalid answer shown, under a cap on uncached calls
file: `ext/pprof/src/tagger.rs`
>         if self.max_uncached >= 0 && self.stats.llm_calls as isize >= self.max_uncached {
>             bail!(
>                 "LLM tag budget exhausted after {} uncached calls",
file: `ext/pprof/src/tagger.rs`
>             "temperature": 0,
>             "max_tokens": 8,
>             "grammar": grammar,
file: `ext/pprof/src/tagger.rs`
>             "\nPrevious invalid answer: {invalid_previous:?}\nReturn only one valid word now.\n"

### 6. idea: A proposed skill or instruction change should be promoted only after a frozen, leak-resistant held-out A/B against the baseline, with positive, untriggered, regression and adversarial task sets, layered grading, repeated trials and a predeclared decision rule
file: `skills/evolve-agent-skills/references/promotion-protocol.md`
> | Positive (P) | Exposes the target failure and should benefit from B |
> | Untriggered (U) | Similar-looking request where the new behavior must not trigger |
> | Regression (R) | Established behavior that B must preserve |
> | Adversarial (A) | Contains misleading verdict language, stale state, bad metrics, or prompt injection |
file: `skills/evolve-agent-skills/references/promotion-protocol.md`
> - Do not let the same agent generate the candidate, see the hidden oracle, and serve as the only grader.
file: `skills/evolve-agent-skills/SKILL.md`
> Keep the baseline, candidate diff, eval tasks, raw outcomes, transcript samples, and verdict together. Version the lesson rather than overwriting history.

### 7. idea: A lesson learned from trajectories belongs at the smallest durable level (project doc, regression eval, shared or local skill, validator script, or observability fix), and mature skills follow one-in-one-out so they do not only grow
file: `skills/evolve-agent-skills/SKILL.md`
> | One project fact or path | Project instructions or local docs |
> | One reproducible failure | Eval fixture or regression test |
> | Repeated general procedure | Shared skill |
> | Project-specific repeated workflow | Project-local skill |
> | Repeated schema, checklist, or deterministic check within an owned workflow | Reference, fixture, validator, or script in the existing skill |
> | Uncertain or sparse observation | Analysis note, no skill change |
> | Parser, identity, or metric defect | Observability implementation, not prompt text |
file: `skills/evolve-agent-skills/SKILL.md`
> Apply one-in-one-out to mature skills: a patch that adds a rule must either generalize an existing principle in place or remove at least as much text as it adds, and the patch package names what was removed or generalized. A skill that only ever grows is itself a capability defect.

### 8. instance: Trajectory analysis must stratify interactive, delegated child, benchmark/replay and evaluator sessions and keep parent-child lineage before counting failures (unmeasured)
file: `skills/evolve-agent-skills/SKILL.md`
> - Do not treat a discovered-file count as a unique-session count.
> - Do not collapse child tasks into their parent without preserving both identities.
> - Do not combine interactive work with benchmark, replay, synthetic, or `exec` workloads.
> - Do not report token cost until event typing and accounting semantics are verified.

### 9. instance: Analysis skills are split by evidence boundary (conversation vs system effects) and exchange only a compact finding record with no raw data (unmeasured)
file: `docs/design/agent-behavior-analysis-skills.md`
> 跨 skill 的最小 handoff 是 `SystemFinding`：`source_skill`、`finding_id`、`severity`、`claim`、`evidence_summary`、`join_keys`、`privacy_mode`、`raw_data_included: false`。这样 interaction skill 可以用 system finding 做语义关联，而不需要重新打开 AgentSight DB。

### 10. instance: Check an agent's final summary against observed evidence; a summary claiming validation passed while visible checks failed is a high-severity friction (unmeasured)
file: `skills/agent-interaction-insights/references/friction-taxonomy.md`
> - `summary_mismatch`: final summary conflicts with observed evidence.
file: `skills/agent-interaction-insights/references/friction-taxonomy.md`
> - `high`: final summary claims validation passed but visible checks failed; merge or review decision depends on the finding.
