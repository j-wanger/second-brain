---
repo: tigerless-labs__agent-memory
url: https://github.com/tigerless-labs/agent-memory
commit: 75531cddfd22e22fa74a426d1803b47c2ce789e2
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, docs/design/index.md, docs/design/write-negotiation.md, packages/core/src/agent_memory/core/injection.py, packages/core/src/agent_memory/core/recall.py, packages/core/src/agent_memory/core/distill.py, packages/core/src/agent_memory/core/manage.py, packages/core/src/agent_memory/core/config.py, packages/core/src/agent_memory/core/redaction.py, packages/adapters/src/agent_memory/adapters/capture.py]
---
agent-memory is a host-agnostic long-term memory runtime for coding agents: markdown files as truth with a rebuildable SQLite index, writes distilled at conversation boundaries by the host agent's own CLI, and a separate sleep-time "Manage" pass that consolidates and forgets under capped, reversible authority.

## Items

### 1. finding: On LongMemEval-S (bounded haystack, 120 episodes), agent-memory scored 52.9% (127/240) pooled accuracy vs 35.8% (86/240) for MemCore and 5.8% (7/120) with no memory.
file: `README.md`
> Measured on LongMemEval-S with a bounded haystack, 120 episodes, `claude -p` (Haiku 4.5) as
> host, one calibrated Sonnet 5 judge, two exam replays per arm.
file: `README.md`
> | agent-memory W2 | **127/240 = 52.9%** | — |
> | MemCore W2 | 86/240 = 35.8% | +37/−17, p=0.009 · +35/−14, p=0.004 |
> | no memory | 7/120 = 5.8% | +61/−4 · +60/−4, p<0.001 |
file: `README.md`
> Absolute numbers are not comparable to published LongMemEval scores — the haystack is bounded
> to 12 sessions per episode, which makes this a write-strategy study rather than a corpus-size
> one. The system-to-system row differs in write and read together, so it is an end-to-end
> comparison and licenses no attribution to either half.
limits: 120 episodes, haystack bounded to 12 sessions; Haiku 4.5 host, one Sonnet 5 judge, two replays per arm; not comparable to published LongMemEval scores; end-to-end comparison that licenses no attribution to write vs read.

### 2. finding: One shared store across hosts: all 9 ordered writer/reader pairs across Claude Code, Codex CLI and Hermes passed, and net contribution over no memory rose from 2/36 to 13/36 (p=0.0074).
file: `README.md`
> **One store, three hosts:** all 9 ordered writer/reader pairs across Claude Code, Codex CLI,
> and Hermes pass — what one host's shell writes, another's finds, specifics intact. Pooled net
> contribution over no memory: 2/36 → 13/36, p=0.0074.
limits: none stated beyond 36 pooled items; full protocol and ledger said to live in docs/experiments.md, which is not in git history.

### 3. technique: Recall returns an L0 hit list (name, path, one-line abstract, anchor, default 8 entries) instead of pasted text; the agent then reads at outline, abstract or full depth as needed.
file: `README.md`
> Recall does not paste text into your context. It answers with an L0 list — one-line abstract,
> file path, anchor, score — and the agent opens what it wants at the depth the task needs:
file: `packages/core/src/agent_memory/core/recall.py`
> class Hit:
>     name: str
>     path: str
>     abstract: str
>     anchor: str
file: `packages/core/src/agent_memory/core/config.py`
>     default_limit: int = 8

### 4. technique: Session-start injection is a byte prefix of the MEMORY.md index cut at the last newline under an 8192-byte budget, never a model summary, as the deterministic floor under BM25/vector recall.
file: `packages/core/src/agent_memory/core/injection.py`
> """The injection track: a byte-prefix of MEMORY.md, never a summary of it.
file: `packages/core/src/agent_memory/core/injection.py`
>     if len(data) <= budget:
>         return data.decode("utf-8")
>     cut = data.rfind(NEWLINE, 0, budget)
file: `packages/core/src/agent_memory/core/config.py`
>     injection_budget_bytes: int = 8192

### 5. technique: BM25 and vector hits are fused by reciprocal-rank fusion with k=60, normalized to a 0..1 relevance.
file: `packages/core/src/agent_memory/core/recall.py`
> RRF_K = 60
file: `packages/core/src/agent_memory/core/recall.py`
>             scores[key] = scores.get(key, 0.0) + 1.0 / (RRF_K + rank)

### 6. technique: Unattended memory maintenance: the reasoner can only accept or refuse core-drafted proposals, accepts are capped per kind per sleep (3 merges, 5 supersedes, 2 splits, 3 deletes), excess is withheld, and nothing is physically removed.
file: `packages/core/src/agent_memory/core/manage.py`
> the deterministic half tidies dates, weight, links and directories; the judged half — merge,
> split, supersede, delete — is ruled by a reasoner that can only choose from the menu the core
> drafted, is capped per kind per sleep, and never removes a file. Every sleep leaves a report,
file: `packages/core/src/agent_memory/core/manage.py`
>             if verdict.accept and accepted.get(proposal.kind, 0) >= caps.get(proposal.kind, 0):
>                 withheld.append(proposal.id)
>                 continue
file: `packages/core/src/agent_memory/core/config.py`
>     max_merges_per_sleep: int = 3
>     max_supersedes_per_sleep: int = 5
>     max_splits_per_sleep: int = 2
>     max_deletes_per_sleep: int = 3

### 7. technique: Write coverage is the system's job: raw session increments are archived at each boundary before distillation; distillation validates ops, runs repair rounds on rejects, queues leftovers as pending, and only then advances the watermark.
file: `packages/adapters/src/agent_memory/adapters/capture.py`
> """Capture at a boundary: archive the increment and mark it consumed. Distilling is not here."""
file: `packages/core/src/agent_memory/core/distill.py`
>         for _ in range(config.repair_rounds):
>             if not leftovers:
>                 break
>             reply = ask(prompts.repair(sheet.render(), _describe(leftovers)))
file: `packages/core/src/agent_memory/core/distill.py`
>         queued = queue.append(session, [spec for spec, _ in leftovers])
>         distilled = max(distilled, batch[-1].index + 1)
file: `CLAUDE.md`
> 4. **Raw material is append-only; distillation is a projection, not a move.** Anything missed
>    by distillation must remain recoverable from `archive/`. Why: "missed by the distiller"
>    must never mean "lost by the system".

### 8. instance: Memory-poisoning containment in the write agent: a memory handle is only nameable for update or supersede once the sheet or a tool result has shown it, so steering via conversation or recalled content can at most create a new file (unmeasured).
file: `docs/design/write-negotiation.md`
> A handle becomes nameable in update and supersede once the reconcile sheet or a tool result has
> shown it; any other handle stays refused, so steering by conversation or recalled content can at
> most produce a new file.

### 9. technique: Secret-shaped strings (bearer/api_key/token/password assignments and sk-/gsk_/hf_/xai- prefixed keys) are regex-redacted before text is stored or projected into memory.
file: `packages/core/src/agent_memory/core/redaction.py`
> """Secret shapes that never enter stored or projected text."""
file: `packages/core/src/agent_memory/core/redaction.py`
> PREFIXED = re.compile(r"(?i)(bearer\s+|(?:api[_-]?key|token|password|secret)\s*[=:]\s*)[^\s,\"']+")

### 10. instance: Agent prompts are written positive-only, stating what to write; prohibitions are reserved for failure modes actually observed in traces, on the view that naming a behavior primes it (unmeasured).
file: `CLAUDE.md`
> - **Agent prompts are positive-only.** State what the model *should* write — never "don't
>   do X"; naming a behavior primes it. Reserve explicit prohibitions for failure modes
>   actually observed in traces.
