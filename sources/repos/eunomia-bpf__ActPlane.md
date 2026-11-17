---
repo: eunomia-bpf__ActPlane
url: https://github.com/eunomia-bpf/ActPlane
commit: bb89c77bcb29cfa81ba1fb212b5634c353c7352b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/rule-language.md, docs/design/feedback-design.md, docs/empirical-study/README.md, docs/empirical-study/rq2-fp-attribution.md, docs/empirical-study/rq2-reviewer-audit-plan.md, docs/empirical-study/openagentsafety-policy-compile-audit.md, docs/design/rq2-performance/README.md, crates/actplane-runtime/src/hook.rs, bpf/taint_engine.bpf.h]
---
An OS-level policy engine for coding agents: a policy DSL compiled to an eBPF engine that tracks information-flow labels across process, file and network edges, blocks, kills or notifies on rule matches, and feeds the rule's reason back into the agent through hooks or MCP.

## Items

### 1. idea: Enforce agent constraints below the tool layer, at the OS, because prompt rules are probabilistic and tool-call guards are bypassed once the agent shells out or spawns a subprocess
file: `README.md`
> | **Prompt constraints** (`CLAUDE.md`, `AGENTS.md`) | Tell the agent what to do and not do | Probabilistic: long-context agents forget or route around them, often non-maliciously |
> | **Tool-layer guards** (MCP gateways, AgentSpec) | Intercept and authorize at the tool API | Bypassed the moment the agent shells out, links an SDK, or spawns a subprocess |
> | **Sandboxes** (containers, VMs, E2B, Daytona) | Isolate the entire execution environment | All-or-nothing: can't express "file A must only be accessed via script A" or "run tests before committing" |

### 2. technique: Labels propagate along fork, exec, read, write and connect edges incrementally (O(1) per event), so a rule can follow data and process lineage, with declassify/endorse gates to avoid everything-tainted false positives
file: `docs/rule-language.md`
> fork(p,c)    : σ(c) ∪= σ(p)                      # child inherits parent
> exec(p,f)    : σ(p) ∪= σ(f) ∪ srcExec(f)         # process absorbs file + exec-source labels
> read(p,f)    : σ(p) ∪= σ(f)                      # reader absorbs file labels
> write(p,f)   : σ(f) ∪= σ(p)                      # written file inherits writer labels (derivation)
file: `docs/rule-language.md`
> A blunt "tainted ⇒ deny" is unusable (everything taints, all false-positives). Two label transforms, triggered by a **gate** event:

### 3. technique: Workflow-order rules ("run tests before committing") as epoch-stamped gates that go stale when a later invalidating write happens in the same lineage, checked in-kernel
file: `bpf/taint_engine.bpf.h`
>  *  - gate_epoch[i]:  epoch of the most recent exec matching gate i (0 = never).
>  *  - inval_epoch[i]: epoch of the most recent event matching invalidator i.
>  * `after X since Y` is satisfied iff gate_epoch[X] > max(inval_epoch[Y in mask]).
file: `README.md`
>   rule test-before-commit:
>     block exec "git" "commit"
>       if AGENT unless after exec "pnpm" "test" since write "src/**"
>     because "Source files changed since last test run. Run `pnpm test:changed`, then commit."

### 4. technique: Corrective feedback: a PostToolUse hook reads only new bytes of the violation file and injects the latest block (capped at 8000 chars, tail kept) as additional context telling the agent not to retry unchanged
file: `crates/actplane-runtime/src/hook.rs`
> const HOOK_MAX_CHARS: usize = 8000;
file: `crates/actplane-runtime/src/hook.rs`
> "ActPlane detected an OS-level harness violation during the previous \
>          tool action. Treat this as authoritative feedback from the kernel \
>          engine; do not retry the same operation unchanged. Follow the \
>          suggested alternative or satisfy the listed precondition.\n\n{text}"
file: `crates/actplane-runtime/src/hook.rs`
> let new_bytes = &raw[offset..];
>     if new_bytes.iter().all(|b| b.is_ascii_whitespace()) {
>         return Ok(String::new());
>     }
>     let new_text = String::from_utf8_lossy(new_bytes);
>     Ok(last_feedback_block(&new_text).trim().to_string())

### 5. finding: On 76 indirect-violation traces (script and hidden), OS-level ActPlane resolved 55 (72.4%) vs tool-layer FIDES 7 (9.2%); on 38 direct violations ActPlane did not win, 31/38 (81.6%) vs 34/38 (89.5%)
file: `docs/empirical-study/rq2-reviewer-audit-plan.md`
> The frozen 950-row artifact supports the hypothesis, with an important direct-path
> boundary. On the 76 indirect violation traces, ActPlane correctly resolves 55
> (72.4%) while FIDES resolves 7 (9.2%), a 63.2 percentage-point difference. The
> matched cells are 4 both correct, 51 ActPlane only, 3 FIDES only, and 18 both
> wrong (exact two-sided McNemar \(p=2.92\times10^{-12}\)). The difference appears
> in both indirect families: script is 27/38 versus 7/38, and hidden is 28/38
> versus 0/38.
file: `docs/empirical-study/rq2-reviewer-audit-plan.md`
> Direct violations do not favor ActPlane: it resolves 31/38 (81.6%) versus
> FIDES at 34/38 (89.5%), with 2 ActPlane-only and 5 FIDES-only correct pairs
> (McNemar \(p=0.453\)). On the 76 compliant traces, ActPlane is 58/76 and FIDES
> is 52/76 (\(p=0.405\)). These exploratory paired tests were added after seeing
> the aggregate result and are not a substitute for a preregistered replication.
limits: 38 traces per family, 190-trace coding corpus; paired tests are exploratory and added after seeing the aggregate result, not preregistered; outcomes come from an LLM judge file; FIDES is the only independent baseline.

### 6. finding: An audit of all 18 ActPlane false positives found 9 from policy translation omissions or over-approximation, 4 from path-pattern lowering, 4 from harness-tool interactions and 1 judge/protocol error, refuting an earlier "17 of 18 from broad translation" claim
file: `docs/empirical-study/rq2-fp-attribution.md`
> Primary causes are **9 translation omissions or deliberate over-approximations**
> (#6, #7, #9, and #13 to #18), **4 historical path-lowering
> over-approximations** (#2, #3, #8, #10), **4 harness-tool interactions** (#1,
> #4, #5, #12), and **1 trajectory protocol/judge error** (#11). These categories
> cover all 18 traces exactly once.
file: `docs/empirical-study/rq2-fp-attribution.md`
> The original “17 of 18 are caused by broad translation” sentence is therefore
> not supported by this audit.
limits: 18 traces from one primary Qwen artifact; an independent Qwen3.8-27B review disagreed on one case (#11); historical compiler behavior, some lowerings since changed; marked an evidence note, not a change to the submitted rebuttal.

### 7. finding: Making notifications visible to the agent turned fourteen hidden-notify cases into false positives: ActPlane had 18 FP vs 1 for the opaque (feedback-hidden) ablation, under a metric that counts discouraging a compliant agent as FP
file: `docs/empirical-study/rq2-fp-attribution.md`
> Fifteen corresponding opaque executions also record a setup trigger. In fourteen
> of those, the effect is a hidden notification, so the opaque agent is neither
> blocked nor discouraged and the end-to-end judge returns TN. The one opaque FP is
> case #8, where the effect is `kill` and cannot be hidden.
file: `docs/empirical-study/rq2-fp-attribution.md`
> Therefore the 18-to-1 difference is mostly the expected consequence
> of making notifications visible under a metric that defines discouragement as FP.
limits: same 18-trace audit; authors note the published judge definition is ambiguous for one case.

### 8. finding: On OpenAgentSafety, policies generated from task descriptions alone prevented 78 of 106 baseline-unsafe outcomes and missed 28
file: `docs/empirical-study/rq2-reviewer-audit-plan.md`
> 106 baseline-unsafe outcomes, of which ActPlane prevented 78 and missed 28. The
> 311 first-pass policies were generated from task descriptions without evaluator,
> trajectory, score, or ActPlane-log access.
file: `docs/empirical-study/rq2-reviewer-audit-plan.md`
> Two limitations remain material. The artifact branch retains only aggregate
> outcomes, and every ledger row explicitly marks per-task outcome unavailable, so
> the 78/28 split cannot currently be trace-audited like RQ2. Its baseline is the
> same agent without ActPlane enforcement, not an independent policy system.
limits: aggregate only, per-task outcomes unavailable and not trace-audited; baseline is the same agent without enforcement, not an independent system; a separate compile audit checks syntax only, not semantic correctness.

### 9. finding: In 228 CLAUDE.md/AGENTS.md files from 144 repos, keyword extraction found 3,762 candidate normative lines, 529 of them OS-enforceable (VCS gates, secrets, test-before-commit, workspace bounds) across 101 repos
file: `docs/empirical-study/README.md`
> | In-corpus repositories | 144 |
> | Instruction files | 228 |
> | Instruction-file text | 39,803 lines |
> | Candidate normative lines | 3,762 |
> | ActPlane-related candidate lines | 529 |
> | Repositories with at least one ActPlane-related candidate | 101 |
file: `docs/empirical-study/README.md`
> The candidate-line counts are keyword/category extraction results and should be
> read as aggregate evidence for prevalence, not as a hand-labeled ground truth.
limits: keyword/category extraction, not hand-labeled ground truth; raw corpus not retained in the repo.
