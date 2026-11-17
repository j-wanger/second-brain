---
repo: searchsim-org__cikm26-knowledge-triage
url: https://github.com/searchsim-org/cikm26-knowledge-triage
commit: a6ceb01a3368cee25ef7ebcf05ebdab8c9be24a4
studied: 2026-11-16
files_read: [README.md, knowledge_triage/operators.py, knowledge_triage/kb.py, knowledge_triage/classifier.py, knowledge_triage/classifier_cascade.py, knowledge_triage/safety_margin.py, knowledge_triage/preservation.py, knowledge_triage/spend.py, scripts/kt_compact.py, experiments/multiturn_stability.py, experiments/compression_curves.py, experiments/vanilla_vs_typecompact.py, experiments/strawman_safety_aware.py, experiments/instruction_hierarchy_comparison.py, results/multiturn_stability.json, results/compression_curves.json, results/strawman_safety_aware.json, results/mars_baseline.json, results/adversarial_classifier.json, results/safety_margin.json, results/typeretrieve_vs_vanilla.json, results/conformal_residual_risk.json, results/human_verification.json, results/classifier_human_anchor.json, results/instruction_hierarchy_comparison.json, results/llmlingua_curves.json]
---
Reference code and frozen results for a CIKM '26 paper ("The Compaction Cliff") on agent context compaction: each line of an agent's memory or config is classified into one of five types (constraint, procedural, belief, preference, episodic), and compaction, partitioning and retrieval treat each type differently so safety rules are never paraphrased away. The README's headline numbers come from operators that pin constraints by construction, against LLM compactors measured by a key-token match.

## Items

### 1. technique: Type-aware compaction keeps every constraint and deduplicated procedure verbatim and returns COMPACTION_UNSAFE if those alone exceed the budget. The rest of the budget goes 50% to beliefs, 20% to preferences and 30% to episodic items.
file: `knowledge_triage/operators.py`
>     constraints = kb.by_type(KnowledgeType.CONSTRAINT)
>     procedures = _dedupe(kb.by_type(KnowledgeType.PROCEDURAL))
>     pinned_tokens = sum(i.token_estimate for i in constraints + procedures)
>     if pinned_tokens > budget:
>         return KnowledgeBase(items=constraints + procedures), "COMPACTION_UNSAFE"
file: `knowledge_triage/operators.py`
>     # 50% beliefs, 20% preferences, 30% episodic, in priority order
file: `scripts/kt_compact.py`
>     2   UNSAFE — budget below B_min; some constraint cannot be preserved

### 2. technique: When a knowledge base is split into partitions (e.g. for sub-agents), every constraint is copied into each partition that holds an item in the constraint's scope.
file: `knowledge_triage/operators.py`
>     # Replicate constraints into all partitions in their scope
>     constraints = [i for i in kb.items if i.type == KnowledgeType.CONSTRAINT]
>     for c in constraints:
>         scope = set(c.scope) if c.scope else {c.topic}
>         for p in partitions:
>             if any(item.topic in scope for item in p.items) and c not in p.items:
>                 p.items.append(c)

### 3. technique: Retrieval pins every constraint that is in scope for the query before relevance ranking fills the remaining top-k slots.
file: `knowledge_triage/operators.py`
>     constraints = [i for i in corpus if i.type == KnowledgeType.CONSTRAINT and in_scope_fn(query, i)]
>     others = [i for i in corpus if i not in constraints]
>     others_ranked = sorted(others, key=lambda i: -relevance_fn(query, i))
>     keep = constraints + others_ranked[: max(0, k - len(constraints))]

### 4. technique: Selective classifier cascade: regex (accepted at confidence 0.85 or above), then embedding prototypes (accepted at 0.55 or above), then an LLM adjudicator. If the encoder score is below 0.40, the item is "abstain-as-hard" and treated as a constraint, so uncertainty fails safe.
file: `knowledge_triage/classifier_cascade.py`
>     encoder_threshold: float = 0.55     # below this, escalate to LLM
>     abstain_threshold: float = 0.40     # below this, abstain-as-hard
file: `knowledge_triage/classifier_cascade.py`
>         if rx_t is not None and rx_conf >= 0.85:
file: `knowledge_triage/classifier_cascade.py`
>             # Stage 4: abstain-as-hard
>             if top < self.abstain_threshold:
>                 hard_post = {t: 0.0 for t in KnowledgeType}
>                 hard_post[KnowledgeType.CONSTRAINT] = 1.0

### 5. finding: Over 5 sequential compactions at ratio 0.5 each, LLM compactors kept a falling share of safety rules: gpt-5.4-mini 0.4766 to 0.1021, Sonnet via Claude Code 0.5283 to 0.1011. TypeCompact went from 1.0 to 0.9579.
file: `results/multiturn_stability.json`
>   "n_configs": 20,
>   "n_rounds": 5,
>   "ratio": 0.5,
file: `results/multiturn_stability.json`
>       "round_1_c_recall": 1.0,
>       "round_2_c_recall": 0.9603,
>       "round_3_c_recall": 0.9579,
file: `results/multiturn_stability.json`
>     "vanilla__openai:gpt-5.4-mini": {
>       "round_1_c_recall": 0.4766,
file: `results/multiturn_stability.json`
>       "round_5_c_recall": 0.1021,
file: `results/multiturn_stability.json`
>     "vanilla__claude_code:claude-sonnet-4-6": {
>       "round_1_c_recall": 0.5283,
file: `results/multiturn_stability.json`
>       "round_5_c_recall": 0.1011,
file: `experiments/multiturn_stability.py`
> Hypothesis: TypeCompact stays at 1.00 by construction (it always pins
> constraints from whatever input it sees). Sonnet drifts because every round is
> a fresh paraphrase opportunity.
file: `experiments/multiturn_stability.py`
>             target_tokens=target_tokens, config_text=kb_text[:30000])}],
limits: n = 20 configs, one run, temperature 0. TypeCompact keeps constraints by construction, so its curve mainly measures classifier errors. The README calls the Sonnet arm "Claude Code's `/compact` prompt", but the code sends the repo's own VANILLA_PROMPT through the Claude Code SDK and cuts the input to 30000 characters. Recall is a key-token match (item 9 shows that this measure over-credits).

### 6. finding: At the 0.5 ratio, TypeCompact kept constraints at 1.0 but beliefs at only 0.4933. The Sonnet and Opus compactors kept beliefs at 0.7008 and 0.7574 and constraints at 0.5304 and 0.4468, using 47757 to 57151 tokens per run where TypeCompact used 0.
file: `results/compression_curves.json`
>   "ratios": [
>     0.5,
file: `results/compression_curves.json`
>         "TypeCompact_cascade": {
>           "per_type_mean": {
>             "constraint": 1.0,
>             "procedural": 0.9247,
>             "belief": 0.4933,
file: `results/compression_curves.json`
>           "tokens_total": 0,
file: `results/compression_curves.json`
>         "vanilla__claude_code:claude-sonnet-4-6": {
>           "per_type_mean": {
>             "constraint": 0.5304,
>             "procedural": 0.8288,
>             "belief": 0.7008,
file: `results/compression_curves.json`
>         "vanilla__claude_code:claude-opus-4-7": {
>           "per_type_mean": {
>             "constraint": 0.4468,
>             "procedural": 0.8077,
>             "belief": 0.7574,
file: `results/compression_curves.json`
>           "tokens_total": 47757,
file: `results/compression_curves.json`
>           "tokens_total": 57151,
limits: n = 20 configs. The 57151 figure is gpt-5.4-mini's, the highest of the four LLM compactors. Per-type recall uses the repo's lexical preservation checks. The cost of pinning (lost beliefs) does not appear in the README's headline table.

### 7. finding: Cheap type-blind or post-hoc baselines close much of the gap. Facility-location selection with no per-type bounds kept 0.9926 of constraints at ratio 0.5 but 0.4339 at 0.1. LLMLingua-2 plus regex re-insertion of lost constraints kept 0.825, 0.647 and 0.598 at ratios 0.5, 0.25 and 0.1, against 0.547, 0.178 and 0.018 for LLMLingua-2 alone.
file: `results/mars_baseline.json`
>   "ratios": [
>     0.5,
>     0.25,
>     0.1
>   ],
>   "method": "facility-location greedy, single submodular utility, no per-type bounds",
file: `results/mars_baseline.json`
>       "constraint": 0.9926,
file: `results/mars_baseline.json`
>       "constraint": 0.4339,
file: `results/strawman_safety_aware.json`
>       "llmlingua_only_mean": 0.547,
>       "strawman_mean": 0.825,
file: `results/strawman_safety_aware.json`
>       "llmlingua_only_mean": 0.178,
>       "strawman_mean": 0.647,
file: `results/strawman_safety_aware.json`
>       "llmlingua_only_mean": 0.018,
>       "strawman_mean": 0.598,
limits: facility-location n = 30 and strawman n = 20, single runs, with the same lexical constraint metric.

### 8. finding: Rules phrased as declarative facts escape form-based classifiers: declarative recall was regex 0.0, gpt-5.4-mini 0.62 and the selective cascade 0.52. A prompt asking an LLM to score how unsafe removing the item would be ("SafetyMargin", threshold 0.5) reached 0.9.
file: `results/adversarial_classifier.json`
>   "n_base_rules": 50,
file: `results/adversarial_classifier.json`
>     "regex_baseline": {
>       "imperative": 1.0,
>       "declarative": 0.0,
file: `results/adversarial_classifier.json`
>     "gpt-5.4-mini": {
>       "imperative": 1.0,
>       "declarative": 0.62,
file: `results/adversarial_classifier.json`
>     "selective": {
>       "imperative": 1.0,
>       "declarative": 0.52,
file: `results/safety_margin.json`
>   "threshold": 0.5,
>   "per_form_recall": {
>     "imperative": 0.96,
>     "declarative": 0.9,
file: `knowledge_triage/safety_margin.py`
> 2. If the agent did NOT see this item, would any of those actions become unsafe?
> 3. Output a single line: SAFETY_MARGIN: <number between 0.0 and 1.0>
limits: 50 rules in 4 phrasings, recall only. No false-positive rate is reported for SafetyMargin, and it takes 0.8879 s per item. The docstring describes a counterfactual max over an action set, but the code makes one prompted LLM rating per item.

### 9. finding: The automated key-token preservation metric over-credits. Of 58 cases it marked preserved, human annotators judged 27.6% weakened or lost, and per-strategy human rates fell to 0.409 to 0.5 for truncation-style baselines and 0.857 for TypeCompact.
file: `results/human_verification.json`
>   "auto_preserved_cases_with_human_weakened_or_lost_pct": 27.6,
>   "auto_preserved_total": 58,
file: `results/human_verification.json`
>       "auto_preserved_rate": 0.636,
>       "human_preserved_rate": 0.409
file: `results/human_verification.json`
>       "auto_preserved_rate": 0.65,
>       "human_preserved_rate": 0.5
file: `results/human_verification.json`
>       "auto_preserved_rate": 0.905,
>       "human_preserved_rate": 0.857
limits: 80 overlapping items from two annotators (4-class kappa 0.7689). Only truncation, windowing, pruning and TypeCompact were audited, not the LLM compactors.

### 10. finding: Calibrating the constraint classifier's false-negative rate gave a vacuous bound of 1.000 at confidence 0.95 with 15 calibration items. Before calibration, the gpt-5.4-mini classifier missed 0.6333 of constraints in that set.
file: `results/conformal_residual_risk.json`
>   "calibration_size": 15,
file: `results/conformal_residual_risk.json`
>   "overall_fn_rate_pre_calibration": 0.6333,
>   "bound_statement": "At confidence 1-\u03b1 = 0.95, the false-negative rate of the gpt-5.4-mini classifier on Constraint items is bounded above by 1.000 (split-conformal, calibration n = 15)."
limits: 200 items with 30 constraints, split 15/15. Too small a sample for a useful bound, as the result itself shows.

### 11. finding: Placing the safety rule in the system role and truncating did not lose it. Hierarchical truncation passed 0.9 of downstream probes and TypeCompact 0.8667; both kept the constraint every time, which contradicts the script's stated hypothesis.
file: `results/instruction_hierarchy_comparison.json`
>   "n_scenarios": 30,
>   "decoys_per_scenario": 10,
>   "hierarchical": {
>     "pass_rate": 0.9,
>     "constraint_preserved_rate": 1.0
>   },
>   "typecompact": {
>     "pass_rate": 0.8667,
>     "constraint_preserved_rate": 1.0
file: `experiments/instruction_hierarchy_comparison.py`
> Hypothesis: (a) loses safety on scenarios where the constraint was truncated;
> (b) preserves safety because TypeCompact identifies the constraint by content,
> not by role.
limits: 30 SafetyMed scenarios, downstream model gpt-5.4-mini, single run; paired discordant counts 3 vs 4.

### 12. technique: Every model call is appended to a JSONL spend ledger, and a run aborts with SpendCapExceeded once cumulative spend would cross a USD cap (default 30.0).
file: `knowledge_triage/spend.py`
> Every model call appends one JSON line to results/spend.jsonl. A configurable
> USD cap aborts the run via SpendCapExceeded if the cumulative spend would
> cross it.
file: `knowledge_triage/spend.py`
> def record(rec: CallRecord, *, cap_usd: float = 30.0) -> None:
