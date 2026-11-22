---
name: Learn the context policy instead of fixing it
aliases: [self-edited context, context language models]
kind: pattern
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: persist-state-before-context-loss, type: overlaps, why: "shared: deciding what survives when context must shrink; differs: here the model edits the live context under a learned policy rather than saving state before a fixed drop"}
  - {to: agent-writable-state-is-attack-surface, type: contrasts, why: an editable context is agent-writable state that steers later turns, so injected or self-written instructions can persist}
  - {to: raw-value-summary-key, type: supports, why: a fixed summary policy loses verbatim facts the model could have kept}
---
Every fixed context-management policy, such as compaction at a threshold or a fixed tool menu, fails on some task. Learn the policy instead, from runs: let a capable model edit its context, or an outside controller choose what to load.

## Implementations
- bound: sources/repos/aisa-group__compaction.md: a fixed trigger compacts when provider-reported tokens reach the input limit minus a reserve of min(20,000, max output), the contrary practice; no failure of it shown (unmeasured)
- notes/items/arxiv-org-abs-2609-37725.md: context written to a file the model edits with shell tools; system prompt and task re-pinned as a protected prefix; policy learned by prompt evolution or RL
- notes/items/arxiv-org-abs-2610-22732.md: TokenEconomizer: a controller outside the agent learns per repository which facts, tools and turn budget to give, from the agent's own traces, using only levers the CLI exposes
- notes/items/gh-microsoft-tokeneconomizer.md: the released plugin reads each finished session log and keeps per-repository state, cutting repeated waste without touching the agent
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: lean, capped and short compaction and tool-description variants ship beside the defaults, which the note reads as A/B tests of context policy (inferred)
- notes/items/arxiv-org-abs-2610-02163.md: the right moment to compact is a task-phase boundary, such as after a bug is localized and before the edit, not when context nears a length limit; the model learns when
- sources/repos/aisa-group__compaction.md: a compact tool the model calls with its own summary (unmeasured)
- sources/repos/anthropics__claude-quickstarts.md: pruning is cheap now, maybe dearer later; summarizing costs a call (unmeasured)
- +3 more like these: notes/items/arxiv-org-abs-2609-37725.md; notes/items/gh-championswimmer-pi-context-prune.md; sources/repos/kenneth-ge__opencode-context-engineering.md
- notes/items/arxiv-org-abs-2609-37725.md: injected or self-written instructions can persist in an editable context, a risk the authors name (unmeasured)
- bound: notes/items/gh-championswimmer-pi-context-prune.md: model-chosen pruning (the agent calls a prune tool on a prompt heuristic of 8-12 calls) depends on model discipline, and its README calls it less predictable than event-triggered pruning (unmeasured)
- sources/repos/kenneth-ge__opencode-context-engineering.md: an OpenCode fork gives the model tools to truncate, summarize, list and retrieve its own tool outputs, finer than whole-history compaction, with every removal reversible (unmeasured as a policy)

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-16 b30: refined with TokenEconomizer; statement widened to cover a controller outside the agent (minimal edit of an unsigned b30 statement); fixed-context-tricks-vary-by-repo, controller-cut-cost-held-pass (evidence+) and learned-context-pays-after-six-tasks (evidence-) attached
- 2026-11-16 b53: refined with the TokenEconomizer repo; statement unchanged
- 2026-11-16 b53: refined with Live-SWE-agent; statement unchanged
- 2026-11-16 b54: harness-gain-vanished-wide-window (evidence+) attached from Same Model, Different Harness; statement unchanged
- 2026-11-16 f-b53: Live-SWE-agent line removed (verifier b53, log 8031): writing tools within one task is runtime tool creation, held by write-tools-during-the-task, not a learned context policy; per-step-tool-reminder-raised-solve and self-tooling-hurt-weak-models detached (logs 8032, 8034); statement unchanged
- 2026-11-16 b59: bounded with pi-context-prune; statement unchanged
- 2026-11-16 b60: refined with the Claude Code system-prompts corpus; middleware-rewrites-tools-per-call attached from Deep Agents; statement unchanged
- 2026-11-16 b65: refined with the AutoCompact paper; statement unchanged
- 2026-11-16 f-b60: Claude Code system-prompts Implementations line removed (verifier b60, log 9318): shipping alternative compaction prompts beside a default that stays default is one fixed policy, not a learned one, and the A/B reading was the note's inference; statement unchanged
- 2026-11-17 b73: refined with the FlakyGuard paper; statement unchanged
- 2026-11-17 f-b73: verifier b73 (log 11293): Implementations line removed; model-guided-call-graph-context already carries this source here as a technique
- 2026-11-17 b83: rank-commands-before-writing-rules (technique) attached from tokenjuice; statement unchanged
- 2026-11-17 b111: refined with the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b111: second line from the aisa-group compaction fork (fixed overflow threshold); statement unchanged
- 2026-11-17 b113: refined with the claude-quickstarts repository; statement unchanged
- 2026-11-17 b118: refined with the pi-context-prune repo study; statement unchanged
- 2026-11-17 f-b111: aisa-group fixed-trigger line marked as the contrary practice (verifier b111, log 15779): a fixed threshold is what this idea argues against, and no failure of it is shown; statement unchanged
- 2026-11-17 f-b118: pi-context-prune repo line removed (verifier b118: the b59 bound line already records the same prune tool and 8-12 call rule); statement unchanged
- 2026-11-17 b125: refined with the Context Language Models repo study; seven evidence items attached (four techniques, three findings); statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17322): Context Language Models repo line removed; the CLM paper line already records the editable context file with the pinned system prompt and task; statement unchanged
- 2026-11-18 b135: refined with the opencode-context-engineering repo study; statement unchanged
- 2026-11-16 p: owner accepted proposal learn-the-context-policy@b53; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
