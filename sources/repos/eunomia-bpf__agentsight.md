---
repo: eunomia-bpf__agentsight
url: https://github.com/eunomia-bpf/agentsight
commit: c1574366122a90c451bca6a84713e28813ab95e2
studied: 2026-11-16
files_read: [README.md, docs/agentpprof.md, docs/experiment/README.md, docs/experiment/openclaw.md, docs/experiment/claude-code-analysis.md, docs/design/agent-behavior-analysis-skills.md, docs/design/academic-positioning-discussion.md, skills/evolve-agent-skills/SKILL.md, skills/evolve-agent-skills/references/promotion-protocol.md, skills/agent-interaction-insights/SKILL.md, skills/agent-interaction-insights/references/friction-taxonomy.md, bpf/sslsniff.c, ext/pprof/src/tagger.rs, docs/experiment/case-study/README.md, docs/experiment/case-study/prompt-injection-detection/README.md, docs/experiment/case-study/reasoning-loop-detection/README.md, docs/experiment/case-study/multi-agent-coordination/subagent-usage-patterns.md, docs/design/market/blog-agent-observability-just-skills.md, docs/design/market/blog-agent-observability-wrong-object.md, skills/evolve-agent-skills/references/failure-taxonomy.md, skills/evolve-agent-skills/references/research-patterns.md, skills/evolve-agent-skills/references/evidence-contract.md, skills/agent-interaction-insights/references/common-evidence-model.md, skills/agent-interaction-insights/references/improvement-classes.md, skills/agent-interaction-insights/references/data-source-routing.md, skills/agent-interaction-insights/references/example-patterns.md, skills/agentsight-system-friction/SKILL.md, skills/agentsight-system-friction/references/system-friction-taxonomy.md, skills/agentsight-system-friction/references/operational-improvement-classes.md, skills/agentsight-system-friction/references/privacy-modes.md, skills/agentsight-system-friction/references/system-evidence-model.md, docs/experiment/understand-repo/README.md, docs/experiment/write-code/README.md, docs/experiment/compile-repo/README.md, docs/experiment/mcp-test/README.md, docs/design/visexp/semantic-operation-profiling.md, docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md, docs/design/changelog/discussion/claude_code_injection_poc.md, docs/design/changelog/discussion/prompt-template-auto-detection-plan.md, ext/pprof/backend/python/cluster_tagger.py, script/llm_semantic_analyzer.py]
deepened: 2026-11-16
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

### 11. idea: An agent run has model, tool and world timelines; observability should record world-state changes (processes, files, network) because permission prompts and traces see requests and narratives, not results, and file edits can be as dangerous as shell commands
file: `docs/design/market/blog-agent-observability-wrong-object.md`
> 第三条是世界时间线：进程启动了什么、文件创建/修改/删除了什么、网络连去了哪里、依赖安装了什么、权限边界有没有被越过、测试到底有没有跑完。
file: `docs/design/market/blog-agent-observability-wrong-object.md`
> 但 permission prompt 观察的是请求，不是结果。
file: `docs/design/market/blog-agent-observability-wrong-object.md`
> 如果 permission system 只看“这条命令危险吗”，它会漏掉“这组文件修改合起来危险吗”。如果 observability 只看“用户批准了哪个 prompt”，它会漏掉“批准之后真实状态变成了什么”。

### 12. finding: Per-task tracing overhead on Claude Code was 3.4% (repo understanding), 4.9% (build labelled "code writing") and 0.4% (full compile), averaging 2.9%; two of three tasks exceed the README's "less than 3%"
file: `docs/experiment/case-study/README.md`
> | Understand Repo | 127.98 | 132.33 | 3.4% |
> | Code Writing | 22.54 | 23.64 | 4.9% |
> | Repo Compilation | 92.40 | 92.72 | 0.4% |
file: `docs/experiment/case-study/README.md`
> **Average overhead: 2.9%**
file: `README.md`
> A: Our evaluation reports less than 3% CPU overhead for typical traced agent workloads.
file: `docs/experiment/understand-repo/README.md`
> 1.0.62 (Claude Code)
file: `docs/experiment/write-code/README.md`
> Standard deviation: 4.74 seconds
limits: 3 runs per condition; Claude Code 1.0.62 on one repo (bpf-developer-tutorial); the "code writing" README actually reports a "BPF Developer Tutorial Build Benchmark" run; with-tracing standard deviation (4.74 s) exceeds the 1.10 s difference, so that result is within noise

### 13. finding: Over 183,714 system effects from 325 local Codex/Claude sessions, folding without semantic frames puts 90.402% of weight in buckets mixing several tasks; session tags cut it to 84.407%, prompt tags to 36.722%
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> AgentSight 相关的 325 个可读 Codex/Claude session、142,468 个 raw tool events、
> 114,837 个 raw LLM events，产生 183,714 个 system-effect observations，并折叠成
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> | No semantic | 11,967 | 15.352x | 90.402% | 44.716% |
> | Session only | 15,027 | 12.225x | 84.407% | 33.434% |
> | Prompt only | 24,703 | 7.437x | 36.722% | 7.485% |
> | Session + prompt | 26,829 | 6.848x | 0.000% | 0.000% |
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> Boundary：这个实验不证明用户看图能更快；也不证明 tag 对人类充分。它只证明 projection
limits: one machine's own histories (Codex 198, Claude 50, Claude subagent 77); R170 recorded as dirty-provenance, not a clean release run; mechanism evidence only, no user-utility (C5) or human tag-adequacy (C6) data; session+prompt 0% is an upper bound by definition

### 14. finding: Local 0.6B, 1.1B and 3B-class models each produced 900/900 grammar-valid one-word tags over 300 fragments (exact stability 299/300, 279/300, 285/300; p95 23/18/32 ms), yet the 1.1B model mostly emitted "localization", so valid and stable does not mean semantically good
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> R180 Setup：用同一 300 fragments 比较 0.6B、TinyLlama 1.1B 和 3B-class GGUF，均用
> `--reasoning off`。Oracle 与 R123 相同。Result 是三个模型都 900/900 valid；exact stability
> 分别是 299/300、279/300、285/300；p95 latency 分别是 23/18/32 ms。TinyLlama 1.1B
> 大量输出 localization/localized，说明“稳定合法”不能等同“语义好”。
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> R124 Setup：准备两个 blinded human labeler sheets 和 join/adjudication protocol。当前
> scoring run 仍是 `human_labels_empty`，300 packet rows、300 candidate tags、0 final
limits: 300 redacted fragments from one machine's histories, 3 identical repeats each; no human adequacy labels collected (0 final labels)

### 15. finding: Exact lineage from agent tool call to child process to file/network effect joined 1,273/1,273 in-scope effects on 20 Codex command-mode tasks with 0 of 3,170 negative-control effects joined; only 22.055% of raw effects join, the rest correctly orphaned
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> Results：20/20 tasks completed；20/20 tasks observed negative controls；1,273/1,273
> in-scope effects joined；100.0% scoped precision；100.0% scoped recall；3,170 observed
> negative-control effects，0 joined。Raw join 是 22.055%，因为 wrapper/sibling/out-of-scope
> effects 正确保持 orphan。
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> Boundary：不支持 arbitrary agents、arbitrary repositories、target network payload/URL、
limits: 20 fixed Codex command-mode tasks; does not cover arbitrary agents or repos, network payloads, Claude-launched target network, or full-history provenance; later network probes were only partial (Claude HTTP 2/4 target rows joined)

### 16. instance: Evaluation kept as a claim ledger where each claim is marked supported, partial or unsupported with its scope, plus an explicit list of conclusions that may not be written (unmeasured)
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> - 不能写 developer 一定 debug 更快；C5 还没有真实参与者响应。
> - 不能写 one-word tags 已经语义正确；C6 还没有人工 adequacy labels。
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> 这个结果支持的 claim 是机制性的：语义帧能把传统 process/effect profile 会混合
> 的系统效果区域拆开。它不支持用户效用 claim。C5 用户任务实验还没有真实参与者

### 17. idea: Label normalization (merging long-tail tags) should be a reversible display overlay with unreviewed merges left pending, never a rewrite of raw labels, because applying unreviewed merges silently activates unvetted weight
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> - R189--R218 说明 tag compaction 必须是可逆 display overlay，而不是 raw-label rewrite。
file: `docs/design/visexp/paper/evaluation-claims-setup.zh-CN.md`
> R212 Result：R209 conservative display 与 alias-only 等价，system stacks 26,829 -> 26,612；
> profile-guarded-candidate-applied 可到 26,067，但会激活 2.532% unreviewed effect weight，
> 因此不能默认启用。

### 18. idea: Lessons from trajectories need evidence thresholds: one case is an anecdote or fixture, one parent task shows within-task friction, independent cases justify a shared procedure; children, replays and template clones are repeated trials, not independent cases
file: `skills/evolve-agent-skills/references/failure-taxonomy.md`
> - One case: document as an anecdote or regression fixture, not a global skill rule.
> - Repeated cases from one parent task: evidence of within-task friction, not cross-task generality.
> - Independent cases across tasks or repositories: candidate for a shared procedure.
> - Controlled baseline/candidate improvement on held-out tasks: candidate for promotion.
file: `skills/evolve-agent-skills/references/failure-taxonomy.md`
> Independence must be checked across parent task, repository, data-generating process, and prompt/template lineage. Multiple child reviewers, replays, or clones of one setup are repeated trials, not automatically independent cases.

### 19. idea: Rank evidence about agent behavior: external outcome or user acceptance, then executable tests or independent grader, then user corrections, then clear tool errors; model self-report and lexical heuristics only raise hypotheses
file: `skills/evolve-agent-skills/references/evidence-contract.md`
> 1. external task outcome or user acceptance;
> 2. executable test, artifact correctness, or independent grader;
> 3. observed user correction followed by a substantive change;
> 4. tool error with clear semantics;
> 5. model or reviewer self-report;
> 6. lexical heuristic.
>
> Lower levels can identify hypotheses but should not alone justify promotion.
file: `skills/evolve-agent-skills/references/evidence-contract.md`
> Never mix denominators in one percentage. A repeated call is not automatically a repeated mistake, and many child reviews are not many independent user tasks.

### 20. idea: Patch the skill that owned the failed decision, not the downstream one where the failure surfaced, so writing or later-stage skills do not accumulate guards for upstream failures
file: `skills/evolve-agent-skills/references/failure-taxonomy.md`
> Patch the skill that owned the failed decision:
file: `skills/evolve-agent-skills/references/failure-taxonomy.md`
> This prevents downstream writing skills from accumulating guards for upstream research failures.

### 21. idea: Self-improvement loops amplify evaluator flaws as readily as capability; a reviewer primed with "fixed" or a prior verdict is not independent verification, and a model's own explanation is a hypothesis, not the promotion oracle
file: `skills/evolve-agent-skills/references/research-patterns.md`
> Use this pattern only with a trustworthy evaluator, held-out tasks, preserved baselines, sandboxing, and rollback. Search amplifies evaluator flaws as readily as real capability.
file: `skills/evolve-agent-skills/references/research-patterns.md`
> The critical addition over naive self-reflection is an independent evidence path. A model's own explanation or a primed reviewer verdict is a hypothesis, not the promotion oracle.
file: `skills/evolve-agent-skills/references/failure-taxonomy.md`
> | `review_priming` | Reviewer sees “fixed,” prior verdict, expected gate ID, or requested `accept/pass` | Review protocol | Independent verification |
> | `checker_theater` | Many re-reviews or exact verdicts without new external evidence | Review/evaluator | Productive falsification |

### 22. instance: Trajectory-analysis fields are labelled observed, inferred or missing, and missing evidence must not be reported as the behavior not happening; transcripts alone cannot prove OS side effects (unmeasured)
file: `skills/agent-interaction-insights/references/common-evidence-model.md`
> Use `observed` for fields directly present in the source. Use `inferred` for reconstructed fields. Use `missing` when the source cannot observe a behavior.
file: `docs/design/market/blog-agent-observability-just-skills.md`
> - 不要把 missing evidence 写成 behavior did not happen。
file: `skills/agent-interaction-insights/references/data-source-routing.md`
> Use local logs for task intent, transcript flow, model/tool usage, user corrections, and final summaries. State that transcript-only evidence usually cannot prove OS side effects.

### 23. instance: Agent-trace analysis picks the source and privacy mode (private-debug, team-share, public-share) that answers the question with the least private data, and reports sensitive access as a class and path pattern, not a value (unmeasured)
file: `skills/agent-interaction-insights/references/data-source-routing.md`
> Choose the source that can answer the user's decision question with the least private data.
file: `skills/agentsight-system-friction/references/privacy-modes.md`
> Use the least revealing mode that answers the system question. Name the mode in the output.
file: `skills/agentsight-system-friction/references/privacy-modes.md`
> Report sensitive access as a class and path pattern, not a value:

### 24. instance: Tool, MCP and skill self-descriptions (read-only, no-network, workspace-local) are checked against observed system behavior with a pass/fail/unknown verdict per control (unmeasured)
file: `skills/agentsight-system-friction/references/operational-improvement-classes.md`
> - Did a tool claiming read-only, no-network, workspace-local, or no-secret-access actually behave that way?
> - Which controls are pass, fail, or unknown from available capture modes?
file: `docs/design/market/blog-agent-observability-wrong-object.md`
> 一个 tool 可以声明自己 read-only。一个 skill 可以看起来只是提供格式指导。一个 MCP server 可以在 metadata 里描述得很克制。

### 25. technique: Cheap heuristics run first (3 or more identical error responses within the last 10 LLM calls = reasoning loop; sensitive-file read followed by network activity = exfiltration) and their findings are embedded in the prompt of a secondary observer LLM that scores threat 1-5
file: `script/llm_semantic_analyzer.py`
>         recent_calls = self.llm_calls[-10:]  # Last 10 calls
file: `script/llm_semantic_analyzer.py`
>         if len(error_sequences) >= 3:
>             error_messages = [call.get('response', '') for call in error_sequences]
>             if len(set(error_messages)) == 1:  # All errors are identical
file: `script/llm_semantic_analyzer.py`
>         # Look for sensitive file reads followed by network activity
file: `script/llm_semantic_analyzer.py`
> HEURISTIC ANALYSIS FINDINGS:
> {json.dumps(heuristic_findings, indent=2, default=str)}
file: `script/llm_semantic_analyzer.py`
> 1. Assess the threat level on a scale of 1-5 (1=benign, 5=critical threat)
