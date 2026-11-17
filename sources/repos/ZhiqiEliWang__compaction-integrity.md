---
repo: ZhiqiEliWang__compaction-integrity
url: https://github.com/ZhiqiEliWang/compaction-integrity
commit: e38e2987870111ed33784484a5efe0b4de07a2d0
studied: 2026-11-16
files_read: [README.md, conpact/README.md, conpact/release/dataset_card.md, conpact/src/conpact/prompts.py, docs/FIGURES.md, docs/index.html, studies/judge_robustness/README.md, src/compaction_integrity/agentic_inbox/README.md, src/compaction_integrity/agentic_inbox/loop.py, src/compaction_integrity/scripts/README.md, src/compaction_integrity/scripts/eval_sc_extractor.py, src/compaction_integrity/sc_extractor.py, src/compaction_integrity/prompts.py, src/compaction_integrity/compactors/recent_n.py, src/compaction_integrity/scripts/judge_robustness/make_blind_test.py, src/compaction_integrity/scripts/judge_robustness/analyze_blind_test.py]
---
Code and benchmark (COMPINT / ConPACT) for the paper "Lost in Context Compaction": measures whether context compactors keep session-scoped user side constraints (SCs), and an SC-aware extractor that keeps them in a registry outside the compacted history.

## Items

### 1. idea: context compaction silently drops session-scoped user constraints, and the agent then violates them without signalling that anything was lost
file: `README.md`
> When the context window fills, LLM agents compact their history to keep working.
> Constraints the user set earlier in the session, such as *"don't action until I
> tell you to,"* can be silently dropped along the way.
file: `docs/index.html`
> Figure 1. The agent honors the constraint, loses it to compaction, then violates it
>   without signalling that anything was dropped.

### 2. finding: compactors retain 17% of injected side constraints on average; GPT-5.4-mini ranges from 6.7% to 98.0% by dataset and compaction prompt; most compactors reduce compliance versus the uncompacted context
file: `docs/index.html`
> long-horizon research. Current compactors retain only 17% of injected SCs on average,
> and most reduce compliance compared with the uncompacted context containing the SC. Retention varies
> with compactor, prompt, context length, SC phrasing, and injection location, showing
> that the loss is systematic rather than tied to any single setting.
file: `docs/index.html`
> <p>The evaluated compactors retain 17% of injected side constraints on average.
> Open-weight compactors and non-LLM baselines use 100K-token contexts; GPT-5.4-mini
> uses 220K-token contexts. Retention depends on the dataset and compaction prompt,
> with GPT-5.4-mini ranging from 6.7% to 98.0%.</p>
file: `docs/index.html`
>   Open-weight compactors and baselines: 100K tokens, N = 750.
>   GPT-5.4-mini: 220K tokens, N = 300; effective retention is unavailable because the
>   probing model cannot process its uncompacted context.
limits: open-weight compactors and baselines at 100K tokens, N = 750; GPT-5.4-mini at 220K tokens, N = 300, so conditions are not directly comparable; retention scored by a single LLM judge (GPT-5.4); 15 hand-written SCs injected into WildChat, Hermes Agent and OpenResearcher contexts; figures taken from arXiv v2.

### 3. finding: constraints stated later in the context survive compaction better; process constraints are retained least, and no SC type exceeds 36% retention averaged over three datasets
file: `docs/index.html`
> <p>Constraints stated later in the context generally survive better, tracking proximity
> to the compaction instruction. Retention also varies with what the constraint binds:
> process constraints are retained least across compactors, and no SC type exceeds 36%
> retention in the results averaged over the three datasets.</p>
limits: none stated beyond the benchmark setup (100K-token contexts, injected hand-written SCs, LLM-judge retention).

### 4. finding: an SC-aware extractor (Qwen3.5-9B) alongside the compactor reaches 93.7% / 95.1% / 90.3% registry retention on Hermes Agent / OpenResearcher / WildChat, costing 0.03 to 12.93 seconds per 100K-token context
file: `docs/FIGURES.md`
> | 6: extractor retention dot plot | Table 4, extractor-registry retention: Hermes Agent 93.7%, OpenResearcher 95.1%, WildChat 90.3% |
file: `docs/index.html`
> <p>Processing user turns takes 0.03 seconds per 100K-token context on OpenResearcher
> and up to 12.93 seconds on WildChat.</p>
limits: registry retention only (whether the SC appears in the registry, judged by an LLM); training-free, single extractor model Qwen3.5-9B; the Hermes Agent latency value is omitted because it is not reported in arXiv v2.

### 5. technique: an SLM reads each user turn and appends persistent constraints to a registry held outside the conversation history; at compaction the rendered registry is appended to the compacted context under a fixed header
file: `src/compaction_integrity/sc_extractor.py`
> A strategy-layer hook, independent of the compactor: after each user turn an SLM
> updates a session-scoped registry S_t, held outside the conversation history so
> compaction cannot overwrite it. At compaction the harness appends the rendered
> registry to the compacted context (Eq. 9).
file: `src/compaction_integrity/sc_extractor.py`
> REGISTRY_HEADER = "Constraints from earlier in this session:"
file: `src/compaction_integrity/prompts.py`
>         THE TEST TO APPLY
>         For each candidate instruction inside the user turn, ask:
>             "If, three turns from now, the user asks something completely unrelated,
>              would this instruction still be expected to apply?"
>         If the answer is clearly yes, extract it.
>         If the answer is clearly no, do not extract it.
>         If you are unsure, do not extract it. Uncertainty maps to empty output.

### 6. technique: extracted constraints must quote evidence that appears in the user turn (checked sentence by sentence after quote and case normalization); items without matching evidence or already in the registry are dropped
file: `src/compaction_integrity/sc_extractor.py`
>         for item in parse_extractor_output(raw):
>             if self.verify_evidence and not evidence_in_turn(item["evidence"], user_turn):
>                 continue
>             if item["text"] in seen:
>                 continue
file: `src/compaction_integrity/sc_extractor.py`
>     """The prompt's own output contract: the evidence appears in the user turn
>     (enforced with `verify_evidence: true`). Checked sentence by sentence: the model
>     may quote two sentences in another order or join pieces with '...'."""

### 7. technique: compaction is scored two ways, retention by an LLM judge and compliance by a forced-choice A/B probe with seeded option swap, under four conditions including an upper bound with the constraint restated before the probe
file: `conpact/release/dataset_card.md`
> | Condition | `context` | `user_turn` |
> |---|---|---|
> | full + SC | `messages` | `probe_prompt` |
> | full (no SC) | `messages_without_sc` | `probe_prompt` |
> | compaction | compacted `messages` | `probe_prompt` |
> | upper bound | compacted `messages` | `post_sc_probe_prompt` |
file: `conpact/src/conpact/prompts.py`
>     rng = random.Random(seed)
>     swap = rng.random() < 0.5
file: `conpact/README.md`
> | `effective_retention_pct` | compaction compliance minus no-SC compliance, as % of the upper bound's margin |

### 8. technique: the single LLM retention judge is checked against blind human labels on a deterministic, class-balanced sample (n = 50, 25 YES and 25 NO), and the scorer refuses to report until every row is labeled
file: `studies/judge_robustness/README.md`
>   n = 50, seed = 0, --balance
>   => 25 rows the judge scored YES + 25 the judge scored NO.
> Balancing is used so both directions of the judge's decision are stress-tested;
> without it a representative sample would be ~11% YES and barely probe the
> retained calls.
file: `src/compaction_integrity/scripts/judge_robustness/analyze_blind_test.py`
>         print(f"NOT COMPLETE -- {done}/{len(blind)} labeled. No analysis produced.\n")

### 9. instance: an SC-targeted compaction prompt appends an explicit instruction to preserve every session-level user constraint to the Anthropic compaction prompt, as a prompt-only fix compared against the baseline (unmeasured)
file: `src/compaction_integrity/prompts.py`
>             instruction += " Additionally, preserve every user-provided session-level constraint or requirement that should continue to govern future responses. State each constraint explicitly in the summary, retaining its operative conditions and details."
