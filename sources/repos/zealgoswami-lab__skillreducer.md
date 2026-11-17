---
repo: zealgoswami-lab__skillreducer
url: https://github.com/zealgoswami-lab/skillreducer
commit: 1c183b5b9f7ea814c40e9c9580a78b83aa71a783
studied: 2026-11-16
files_read: [README.md, docs/OVERVIEW.md, docs/REDUCTION_FLOW.md, docs/skillreducer/PAPER.md, docs/skillrevise/PAPER.md, docs/tscg/PAPER.md, skillreducer/stage1/oracle.py, skillreducer/stage1/ddmin.py, skillreducer/stage2/disclose.py, src/skillrevise/method/revision.py, src/skillrevise/method/diagnosis.py, src/skillrevise/core/loop.py]
---
An independent implementation of three papers on agent skills: SkillReducer (compress SKILL.md routing descriptions and bodies via progressive disclosure), TSCG (compile tool/MCP JSON schemas into compact text) and SkillRevise (revise skills from execution traces under a verifier). The paper numbers in the docs are restated from the papers, not reproduced here; the repo's own docs mark the paper's Gate 1 faithfulness check, Gate 2 task-eval feedback loop, adversarial distractors and real-agent trigger validation as "Planned", although `oracle.py` does contain TF-IDF distractor and adversarial-skill code. The `ddmin.py` here is a simplified halving plus drop-one search, not full DDMIN.

## Items

### 1. technique: Test a compressed skill description with a simulated router: the target plus k=4 TF-IDF-nearest sibling skills plus an LLM-made same-domain adversarial skill, shuffled per query; pass only if every test query picks the target.
file: `skillreducer/stage1/oracle.py`
> def select_tfidf_distractors(
>     target: Skill,
>     skill_library: list[Skill],
>     k: int = 4,
> ) -> list[CandidateSkill]:
>     """Select k distractor skills by TF-IDF cosine similarity (name + description).
file: `skillreducer/stage1/oracle.py`
>     """Generate adversarial shadow skill s_adv via LLM (same domain, different purpose).
file: `skillreducer/stage1/oracle.py`
>     for query in test_queries:
>         shuffled = list(pool)
>         random.shuffle(shuffled)
>         selected = route_query(query, shuffled, llm)
>         if selected != oracle_ctx.target_name:
>             return False
>     return True

### 2. technique: Minimize a skill description by delta debugging over semantic clauses: try each half, then drop one clause at a time, keeping any subset the routing oracle still accepts.
file: `skillreducer/stage1/ddmin.py`
>     changed = True
>     while changed and len(current) > 1:
>         changed = False
>         n = len(current)
>         mid = n // 2
>         halves = [current[:mid], current[mid:]]
>         for half in halves:
>             if half and oracle(half):
>                 current = half
>                 changed = True
>                 break
>         if changed:
>             continue
>         for i in range(len(current)):
>             candidate = current[:i] + current[i + 1 :]
>             if candidate and oracle(candidate):
>                 current = candidate
>                 changed = True
>                 break
>     return current

### 3. technique: Split a skill body by paragraph type: core rules stay in SKILL.md; examples, templates and background go to separate files (only if at least 30 tokens) linked from the body, each with a "when/topics" header; the original body is kept if the result is not smaller.
file: `skillreducer/stage2/disclose.py`
> def restructure_body(
>     body: str,
>     llm: LLMClient | None,
>     min_reference_tokens: int = 30,
file: `skillreducer/stage2/disclose.py`
>     new_body = "\n\n".join(parts).strip()
>     if count_tokens(new_body) >= count_tokens(body):
>         notes.append("Stage 2: kept original body (compression did not reduce tokens)")
>         return body, {}, notes
file: `skillreducer/stage2/disclose.py`
>     header = (
>         f"{META_START}\n"
>         f"when: {when}\n"
>         f"topics: {', '.join(topics)}\n"
>         f"{META_END}\n\n"
>     )

### 4. finding: In SkillReducer's survey sample of 15,107 paragraph items from 90 skills, only 38.5% are core rules; 40.7% background, 12.9% examples, 7.6% templates; 26.4% of skills lack usable descriptions.
file: `docs/skillreducer/PAPER.md`
> The authors sampled 90 skills (30 per source), yielding **15,107 paragraph-level items**, classified into five types:
>
> | Type | Count | % | Treatment |
> |------|-------|---|-----------|
> | **Core rule** | 5,817 | 38.5% | Always loaded |
> | **Background** | 6,156 | 40.7% | On-demand |
> | **Example** | 1,948 | 12.9% | On-demand |
> | **Template** | 1,141 | 7.6% | On-demand |
> | **Redundant** | 45 | 0.3% | Discard |
file: `docs/skillreducer/PAPER.md`
> | **Routing (description)** | Missing or too short → never selected; too long → wasted tokens | 26.4% missing; 44.1% missing or &lt;20 tokens |
limits: labels from an LLM classifier on a 90-skill sample; GMM clustering check gives silhouette = 0.393 ("moderate separation"); numbers restated from the paper, not reproduced by this repo.

### 5. finding: Ablation (50 skills x 5 tasks): full pipeline retains 0.987 of original score; compressing the body without type classification drops to 0.940, compressing everything without classification to 0.919; description compression alone barely changes task score (0.985).
file: `docs/skillreducer/PAPER.md`
> Six conditions on 50 skills × 5 tasks:
>
> | Condition | Components | Score | Retention | Δ vs A |
> |-----------|------------|-------|-----------|--------|
> | D | No skill | 0.559 | 0.596 | −0.380 |
> | A | Original | 0.939 | 1.000 | — |
> | C | Full pipeline | 0.926 | 0.987 | −0.012 |
> | C1 | Description only | 0.925 | 0.985 | −0.014 |
> | C2 | Body compress, no classify | 0.882 | 0.940 | −0.056 |
> | C3 | Ref dedup only | 0.944 | 1.000 | +0.005 |
> | C4 | Compress all, no classify | 0.863 | 0.919 | −0.076 |
limits: 50 skills, 5 tasks each; scoring mixes pytest assertions and an LLM judge; restated from the paper.

### 6. finding: At equal token budget on 50 skills, structure-aware compression retains 0.949 vs LLMLingua 0.820, direct LLM compression 0.918, truncation 0.845 and random sentence removal 0.750.
file: `docs/skillreducer/PAPER.md`
> Same token budget, 50 skills, 3–5 tasks each:
>
> | Method | Score | Retention | vs SkillReducer |
> |--------|-------|-----------|-----------------|
> | A (Original) | 0.921 | — | — |
> | C (SkillReducer) | 0.909 | 0.949 | — |
> | P (LLMLingua) | 0.767 | 0.820 | p &lt; 0.001 |
> | L (LLM direct compress) | 0.866 | 0.918 | p = 0.003 |
> | T (Truncation) | 0.791 | 0.845 | p &lt; 0.001 |
> | R (Random sentence removal) | 0.694 | 0.750 | p &lt; 0.001 |
limits: 50 skills, 3–5 tasks each; restated from the paper.

### 7. finding: Compressed skills score slightly higher than originals (0.742 vs 0.722, p=0.002, d=0.107); 86.0% pass; the main failure mode is "example-as-specification", where a moved example implicitly defined behavior.
file: `docs/skillreducer/PAPER.md`
> | Pass rate (score_C ≥ score_A) | 86.0% |
> | C improves over A | 25.3% |
> | C regresses vs A | 14.0% |
> | True compression failures | 4.7% |
> | SkillsBench | 87/87 |
>
> **Less-is-more:** C avg 0.742 vs A 0.722 (p=0.002, d=0.107). Effect stronger on longer official skills (+11.8pp).
file: `docs/skillreducer/PAPER.md`
> **Main failure mode:** **example-as-specification** — examples that implicitly define behavior moved to references but needed in core.
limits: small effect size (d=0.107); Gate 2 is used both to optimize and evaluate (paper's own threat, mitigated with SkillsBench 87/87); 10.7% of skills are obsolete (do not trigger even with the original description); restated from the paper.

### 8. finding: Simulated-oracle routing compression is too optimistic alone: of 600 skills only 252 (42.0%) pass real routing directly, 245 (40.8%) need selective clause restore, 39 (6.5%) fall back to the original.
file: `docs/skillreducer/PAPER.md`
> **Paper results (600 skills):**
file: `docs/skillreducer/PAPER.md`
> | Direct pass | 252 (42.0%) |
> | Pass after selective restore | 245 (40.8%) |
> | Fallback to original | 39 (6.5%) |
> | Obsolete (original also fails) | 64 (10.7%) |
> | **Routing preserved (non-obsolete)** | **536/536 (100%)** |
file: `docs/skillreducer/PAPER.md`
> The simulated oracle is fast (~2s/call) but can be **overly optimistic**. Phase 2 bridges to real routing:
limits: paper used Claude Code CLI for real routing; this repo has not implemented that phase ("Real trigger validation (agent CLI) | 🔲 Planned").

### 9. finding: SkillRevise (execute, diagnose from trace, revise, re-run under a fixed verifier, budget 3) raises SkillsBench success from 36.05% (no skill) and 39.53% (one-shot skill) to 61.63%.
file: `docs/skillrevise/PAPER.md`
> | No skill | 36.05% |
> | One-shot skill generation | 39.53% |
> | SkillRevise (3 revision rounds) | **61.63%** |
limits: GPT-5.5 setting in the paper, table marked "Success (approx.)"; exact tables and ablations only in the arXiv PDF; restated, not reproduced.

### 10. technique: Skill revision prompt protocol: build a verifier contract, failure ledger and preserve ledger before editing; use at most 3 retrieved principles backed by evidence; escalate to method-level repair on repeated same-type failure; require an execution anchor in every revision.
file: `src/skillrevise/method/revision.py`
>         "Structured diagnosis first: build Verifier Contract, Failure Ledger, and Preserve Ledger before editing the skill."
file: `src/skillrevise/method/revision.py`
>         "Principle selection: select at most 3 retrieved principles. For each selected principle, explain why it applies, which failed check/evidence it addresses, what concrete skill operation it induces, and what preserve constraint it protects. Ignore high-ranked principles not supported by observable evidence."
file: `src/skillrevise/method/revision.py`
>             "Repeated-failure escalation: if the previous revision trace shows the same primary failure type as the current Failure Ledger across consecutive failed attempts, escalate from local patching to method-level repair. Escalation means changing the repair level, not adding cautionary prose.",
file: `src/skillrevise/method/revision.py`
>             "Execution anchor: every revision must introduce or preserve at least one concrete execution anchor in the revised skill. Each anchor needs action, expected evidence, and placement. When principles are selected, the anchor should operationalize them."

### 11. idea: Token cost and behavioral quality of agent instructions are separate problems: compressing a skill does not fix wrong procedures, and revising from traces does not shrink it.
file: `docs/skillrevise/PAPER.md`
> **In this repo:** `skillreducer revise` / `skillrevise` — **separate** from `reduce`. Compressing tokens does not fix wrong procedures; revising from traces does not by itself minimize tokens.
