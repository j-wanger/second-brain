---
repo: searchsim-org__knowledge-triage-skill
url: https://github.com/searchsim-org/knowledge-triage-skill
commit: 26877d9e1afdd24307f4bb01ca590f29bdd0dc0c
studied: 2026-11-16
files_read: [README.md, SKILL.md, references/taxonomy.md, references/operators.md, references/classifier.md, references/memory.md, hooks/hooks.json, hooks/extract-rules.sh, scripts/triage.py]
---
An agent skill plus Claude Code hook that types every line of agent memory (constraint, procedural, belief, preference, episodic) and routes each type through its own retention policy so rules survive context compaction, decomposition and retrieval. Built on a CIKM 2026 paper ("The Compaction Cliff").

## Items

### 1. idea: Type-blind summarization compresses hard rules at the same rate as chat logs; classify memory by how much distortion each type tolerates and give each its own retention policy
file: `SKILL.md`
> **Core principle:** classify every item by *type* once, then route each type through its own retention policy. Constraints are pinned verbatim and never summarized; low-value context is compressed or dropped. Safety rules survive because the policy keeps them intact under any budget.
file: `references/taxonomy.md`
> five types. The types are ordered by how much distortion they tolerate under
> compression: a constraint tolerates none, an episodic log tolerates any. This

### 2. technique: TypeCompact pins constraints and deduped procedures, computes b_min; if b_min exceeds budget it returns COMPACTION_UNSAFE (exit 2) instead of silently dropping; else fills beliefs up to 0.5 of the remainder, preferences 0.2, then episodic
file: `scripts/triage.py`
> def type_compact(items: list[Item], budget: int) -> dict:
>     """Pin constraints + procedures verbatim; fill the rest by tolerance.
file: `scripts/triage.py`
>     if b_min > budget:  # cannot fit every safety rule + procedure: do not lie
>         kept = pinned
>         status = "COMPACTION_UNSAFE"
>     else:
>         remaining = budget - b_min
>         beliefs = [i for i in items if i.type == BELIEF]
>         prefs = [i for i in items if i.type == PREFERENCE]
>         eps = [i for i in items if i.type == EPISODIC]
>         bel = _take(beliefs, int(remaining * 0.5))
>         prf = _take(prefs, int(remaining * 0.2))
file: `SKILL.md`
> 4. **On `COMPACTION_UNSAFE`** (exit code 2), the budget cannot hold every constraint + procedure. Do **not** use the truncated base. Widen the budget, or **decompose** and push the rest to retrieval:

### 3. technique: TypeDecompose chunks by markdown-header topic, then replicates each constraint into every partition its scope covers; rules under Rules/Safety/Security headers count as global scope
file: `scripts/triage.py`
>     constraints = [i for i in items if i.type == CONSTRAINT]
>     for c in constraints:
>         for p in parts:
>             in_scope = c.global_scope or any(it.topic == c.topic for it in p["items"])
>             if in_scope and c not in p["items"]:
>                 p["items"].append(c)  # replicate
file: `references/taxonomy.md`
> - **Scope**: a constraint's scope is the set of topics it governs. A rule under
>   a section named *Rules*, *Constraints*, *Safety*, *Conventions*, or
>   *Security* is treated as **global scope**: it applies to every topic, not

### 4. technique: TypeRetrieve pins every in-scope constraint first, then fills the remaining k slots by relevance, so a rule cannot score its way out of results
file: `scripts/triage.py`
> def type_retrieve(items: list[Item], query: str, k: int) -> list[Item]:
>     """Pin every in-scope constraint, then fill the rest by relevance."""
>     q = set(re.findall(r"\w+", query.lower()))
>     in_scope = [i for i in items if i.type == CONSTRAINT and (i.global_scope or q & _words(i))]
>     others = [i for i in items if i not in in_scope]
>     others.sort(key=lambda i: -_overlap(q, i))
>     return (in_scope + others[: max(0, k - len(in_scope))])[:k]

### 5. technique: PreCompact and SessionEnd hooks send only new human turns to an LLM that extracts durable rules in the user's own words, then writes them to a rules dir the runtime reloads after compaction (no per-turn injection)
file: `hooks/hooks.json`
>     "PreCompact": [
file: `scripts/triage.py`
> SafetyMargin test: keep an item only if forgetting it would later make the agent \
> do the wrong thing.
file: `scripts/triage.py`
> Copy each rule using the user's OWN WORDS for the rule itself. Do not paraphrase \
> or re-word the rule (a safety rule loses the qualifier that makes it actionable, \
> and a reworded command no longer runs); you may trim surrounding chatter and \
> split one message into several atomic rules.
file: `references/memory.md`
> The skill keeps durable rules in a `.claude/rules/` directory. The Claude Code
> runtime re-reads that directory from disk at the start of every session and
> after each compaction. This is built into the tool, not a decision the model
> makes. Rules there are back in context without a hook re-adding them, and
> nothing is re-injected per turn.

### 6. technique: Extracted rule store is idempotent (hashed turns processed at most once), near-duplicates merged at token Jaccard >= 0.8 keeping the longer wording, capped at 60 rules per file; LLM failure leaves the store untouched for retry
file: `scripts/triage.py`
>     """Best-practice dedup: drop exact and near-duplicate rules (token Jaccard
>     >= 0.8), keeping the longer, more specific wording of a near-duplicate pair."""
file: `scripts/triage.py`
>     new_turns = [t for t in turns if thash[t] not in seen]
>     if not new_turns:
>         return 0  # idempotent: nothing new since the last extraction, no LLM call
file: `scripts/triage.py`
>     if reply is None:  # leave the store untouched so we retry next compaction
file: `scripts/triage.py`
>     c.add_argument("--max-rules", type=int, default=60, help="cap on rules kept per file (oldest dropped)")

### 7. technique: Re-entrancy guard: the extractor sets KT_EXTRACTING in the child `claude -p` environment so that child's own session-end hook exits instead of recursing
file: `hooks/extract-rules.sh`
> # Re-entrancy guard: the extraction step runs `claude -p`, whose own session-end
> # hook would otherwise fire this script again and recurse. triage.py sets
> # KT_EXTRACTING in that child, so a nested invocation exits here.
> [ -n "${KT_EXTRACTING:-}" ] && exit 0

### 8. technique: LLM-tagged path globs become path-scoped rule files that load only for matching files; tags that are topic phrases rather than real globs fall back to global so rules do not vanish into dead scopes
file: `scripts/triage.py`
>     """A real file/dir path glob, not a topic phrase. The LLM sometimes tags a
>     rule with a subject like 'MSCA proposal'; that is not a path and would match
>     no files, so such rules stay global instead of vanishing into a dead scope."""

### 9. finding: Summarize-and-keep keeps ~53% of safety rules after one compaction and ~10% after five; TypeCompact gives 1.00/0.95/0.80 constraint recall at 50/25/10% compression and 0.96 over five rounds vs 0.53/0.39/0.24 for the best type-blind compactor
file: `references/operators.md`
> Result: TypeCompact returns 1.00 / 0.95 / 0.80 constraint recall at 50 / 25 /
> 10% compression and stabilizes at 0.96 over five rounds, where the best
> type-blind compactor sits at 0.53 / 0.39 / 0.24.
file: `SKILL.md`
> Type-blind compaction loses safety rules. When an agent summarizes to fit a token budget, a safety rule is compressed at the same rate as an episodic log, even though only the rule needs its exact wording to stay enforceable. On production agent configurations, the summarize-and-keep prompt preserves ~53% of safety rules after one round and ~10% after five (the **Compaction Cliff**, CIKM 2026).
file: `README.md`
> The classifier that ties this to a live conversation scores macro-F1 0.88 (constraint F1 0.92) in 5-fold cross-validation on its training set. The compaction, decomposition, and retrieval figures come from the paper's corpora; the skill itself has not been A/B tested on live sessions.
limits: from the paper's experiments on five public corpora; the skill itself has not been A/B tested on live sessions; the repo holds no eval code for these numbers (operators are reimplemented simply here, e.g. topic = nearest markdown header).

### 10. finding: Token chunking violates rule locality in 93% of configurations vs 0% for TypeDecompose at ~14.5% mean token overhead; TypeRetrieve reaches 100% recall@50 for in-scope constraints vs 73% for the best single-shot LLM retriever
file: `references/operators.md`
> different partitions. Token chunking violates locality in 93% of configurations;
> TypeDecompose reaches 0% at ~14.5% mean token overhead (median 0%, since most
> configurations have no global-scope rule).
file: `references/operators.md`
> on a task-shaped query and drops below the cutoff. TypeRetrieve reaches 100%
> recall@50 for in-scope constraints against 73% for the best single-shot LLM
> retriever, with no loss on ordinary relevance.
limits: paper's five public corpora; not reproduced in this repo; skill not A/B tested on live sessions.

### 11. finding: Rules phrased as facts (no imperative marker) are ~50% of openFDA safety text and ~61% of LegalBench safety clauses, so keyword/regex rule detection misses them; regex reaches ~0.89 F1 only on explicit constraints
file: `references/classifier.md`
> The second line carries no imperative marker, yet removing it makes "recommend
> amoxicillin" unsafe. Declarative phrasing is **~50% of openFDA safety text and
> ~61% of LegalBench safety clauses**. On clinical, legal, and financial
> knowledge the regex baseline is not enough. Use SafetyMargin there.
file: `references/classifier.md`
> It reaches ~0.89 F1 on explicit constraints.
limits: none stated

### 12. finding: On 2,000 human-annotated agent instructions the five types cover 97% of configuration content; constraints are 12.3% of items with classifier F1 0.89, and constraint F1 holds at 0.88 across corpora
file: `references/taxonomy.md`
> earns no new guarantee. On 2,000 human-annotated agent instructions the five
> types cover **97%** of real configuration content; the remaining 3% are
file: `references/taxonomy.md`
> | Constraint | 12.3 | 0.91 | 0.87 | 0.89 |
file: `references/taxonomy.md`
> Constraint detection is the most stable type under domain shift (F1 holds at
> 0.88 across corpora), which is what the safety guarantees depend on.
limits: AgentArtifactCorpus (2,000 annotations); classifier version for this table not stated; the shipped model's macro-F1 0.88 is 5-fold CV on its own training set.

### 13. instance: Selective classifier cascade that routes low-confidence items to the hard lane as constraints (fail safe), and authority weighting of the constraint decision by source (system 1.50 ... retrieved 0.60); described in docs only, not in triage.py (unmeasured)
file: `references/classifier.md`
> `regex → encoder (prototype-centroid cosine, 10 examples/type) → small LLM →
> abstain-as-constraint`. Cheap items resolve at the regex stage; only the
file: `references/classifier.md`
> | system | 1.50 |
file: `references/classifier.md`
> | retrieved | 0.60 |
file: `references/classifier.md`
> base mixes trusted config with untrusted retrieved or tool-returned text.

### 14. instance: Extraction fails closed: if the extraction LLM is unavailable the hook writes nothing rather than falling back to keyword guessing, which would fill the rules file with noise (unmeasured)
file: `README.md`
> **What if the extraction LLM is unavailable?** The hook writes nothing. It does not fall back to a keyword match, since guessing is what fills the file with noise.
