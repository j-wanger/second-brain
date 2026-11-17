---
repo: simple-agent-lab__RSIHub
url: https://github.com/simple-agent-lab/RSIHub
commit: d6554299c58bf0fe2db04ddda0277f9db67ea680
studied: 2026-11-16
files_read: [README.md, docs/concepts/design.md, docs/results/paper-poster-skill-evolution.json, docs/assets/benchmark-results-rsihub-v2.svg, src/evolve/surface.py, src/evolve/public_feedback.py, src/evolve/mutate_budget.py, src/evolve/trace_analysis.py, src/evolve/splits.py, library/novelty/diff_similarity.py, library/reflect/credit.py]
---
RSIHub is a framework for agent-evolution methods (hill climbing, GEPA, AHE, Hyperagents, A-Evolve): it runs candidate agents against a frozen evaluator, records every generation's lineage in git and an archive file, and composes each method from swappable stage operators.

## Items

### 1. idea: Evolving agents need a fixed loop where the method chooses selection, analysis and mutation, but the framework alone owns evaluation, so method comparisons stay honest and the evaluator cannot be edited.
file: `README.md`
> Evaluation is never a selectable operator — it stays framework-owned.
file: `docs/concepts/design.md`
> The governing boundary is simple: framework code owns the mechanics that make
> scores trustworthy; a recipe selects the evolvable policy.

### 2. technique: Every changed path in a candidate diff is checked against the recipe's declared mutable surface; the evaluator, archive and framework code are always excluded, so edits there count as violations.
file: `src/evolve/surface.py`
> IMPLICIT_EXCLUDES = ("evaluator/**", "archive.jsonl", ".evolve/**", "evolve")
file: `src/evolve/surface.py`
>     for path in paths:
>         if any(_matches(path, pattern) for pattern in excludes):
>             violations.append(path)
>             continue

### 3. technique: Data is split into train, gate and sealed; the seed is also scored on the sealed split as a non-selectable anchor kept out of the feedback the mutator sees.
file: `src/evolve/splits.py`
> SPLIT_NAMES = ("train", "gate", "sealed")
file: `docs/concepts/design.md`
> same snapshot on the complete non-empty `sealed` split. The sealed result is a
> non-selectable `anchor`, is stored as auxiliary evidence, and is excluded from
> the mutation feedback projection.
file: `src/evolve/public_feedback.py`
>         result["evals"] = [archive_row(e) for e in row["evals"] if isinstance(e, dict) and e.get("purpose") != "anchor"]

### 4. technique: Feedback passed to operators is a whitelist projection: only listed numeric metrics, and the gate verdict with its private diagnostic text replaced.
file: `src/evolve/public_feedback.py`
> def archive_row(row: dict[str, Any]) -> dict[str, Any]:
>     """Exclude task vectors, free prose, verifier exceptions and arbitrary extras."""
file: `src/evolve/public_feedback.py`
>                 "reason": "host gate decision; private diagnostic text omitted",

### 5. technique: A novelty check rejects a candidate whose diff is at least 0.98 similar (difflib ratio) to any of the last 8 accepted diffs; an empty diff counts as a duplicate.
file: `library/novelty/diff_similarity.py`
> `novelty = 1 - max_similarity`; the candidate edit is accepted only when the closest
> prior diff is below `threshold` similarity (default `EVOLVE_NOVELTY_THRESHOLD`,
> 0.98). An empty diff (no-op candidate edit) is treated as a duplicate.
file: `library/novelty/diff_similarity.py`
>         "history_k": integer(default=8, minimum=1),

### 6. technique: A reflect operator credits a generation's note as a playbook insight once its predicted fixes are verified, accumulating credit across the lineage in append-only records for later mutators to consult.
file: `library/reflect/credit.py`
> Reads the ledger and, for every generation whose predictions were verified
> (`verified_fixes`), credits the candidate note as an insight. Emits full-state
> op lines (append-only; folding by id gives current state) so an insight's credit
> accumulates across the lineage — the memory a future mutate operator can consult and
> report as `used_insights`. Never rewrites the playbook.

### 7. technique: Trace analysis clips each trace field to 1200 characters with a marker recording how many characters were cut, before it reaches the mutator.
file: `src/evolve/trace_analysis.py`
> def _clip(text: object, limit: int = 1200) -> str:
>     value = str(text or "").strip()
>     return value if len(value) <= limit else value[:limit] + f"\n...[truncated {len(value) - limit} chars]..."

### 8. finding: Evolving a Paper2Poster skill (instructions, references and validation scripts) raised the deterministic completion pass rate from 1/4 at Gen 0 to 4/4 at Gen 2, with one attempt per task.
file: `README.md`
> Across the four-paper showcase, the deterministic completion pass rate moved
> from **1/4** at Gen 0 to **4/4** at Gen 2. The trials ran concurrently through Harbor's local
file: `docs/results/paper-poster-skill-evolution.json`
>     "attempts_per_task": 1,
limits: 4 papers, 1 attempt per task, model recorded as gpt-5.6-sol; authors say "This is a representative evolution run rather than a broad benchmark"; paper fidelity remained advisory reviewer feedback, not a gate.
