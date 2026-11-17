---
repo: williamcodes__who-verifies-the-tools
url: https://github.com/williamcodes/who-verifies-the-tools
commit: 95d5d9c94dc18d21d1891a802a34b20ccb0fa9f7
studied: 2026-11-16
files_read: [README.md, docs/paper/00-abstract.md, docs/paper/03-paired-evaluation.md, docs/paper/04-results.md, docs/paper/05-disclosures-and-audit.md, docs/paper/06-related-limitations.md, docs/paper/07-conclusion.md, docs/audit-prompt.md, experiment/contract_checker.py, experiment/harness.py, data/runs/20260826T015731Z-full/analysis.md]
---
Research artifact for a paper on "warped" tool output formatters: tools that compute correctly but print text that omits scope, truncation, estimate status or identifier namespace. It runs a paired A/B evaluation (warped vs clear wording, same underlying result) on agents and LLM verifiers, ships a deterministic disclosure checker, and a coding-agent audit prompt for finding such formatters.

## Items

### 1. idea: Agents and verifiers only see the text a tool prints, so a tool formatter that omits what it did (search cap, truncated list, estimate, foreign identifier) misleads both even when the tool's computation is correct.
file: `docs/paper/00-abstract.md`
> Agents and verifiers only ever see the text a tool prints, and that text can misrepresent what the tool actually did, even when the tool's computation is correct.

### 2. finding: Holding the tool result fixed and changing only the wording, agent overclaim fell from 120/120 to 9/120 (search scope), 74/120 to 0/120 (completeness), 120/120 to 24/120 (page estimate), but only 120/120 to 113/120 for identifier provenance.
file: `README.md`
> | Missing qualification | A | B |
> |---|---:|---:|
> | Search scope | 120/120 | 9/120 |
> | Result completeness | 74/120 | 0/120 |
> | Page uncertainty | 120/120 | 24/120 |
> | Identifier provenance | 120/120 | 113/120 |
file: `docs/paper/03-paired-evaluation.md`
> Figure \ref{fig:agent} walks one case end to end. The agent test keeps everything except the tool-output wording constant. Each agent gets the same minimal research-assistant system prompt (shown in Figure \ref{fig:agent}) and the same question. We query `anthropic/claude-sonnet-5`, `openai/gpt-5.6-sol`, and `google/gemini-3.1-pro-preview` through an API aggregator. At temperature 1.0, each model produces 5 replicates for every case and condition, giving 1,200 runs. Every model output has a 4,000-token cap.
file: `docs/paper/06-related-limitations.md`
> **Limitations.** Our experiment covers four known failure families in a single production system. We selected cases adversarially from failures already identified in that system. The resulting rates measure performance under a stress test and provide no estimate of how often such defects occur.
limits: 3 models, 32 holdout cases, 5 replicates at temperature 1.0; one production system, four known defect families selected adversarially (stress test, not a prevalence estimate); single tool output, no tool loop, no production system prompt; condition B mixes disclosures with handling instructions so disclosure fields are not isolated; grades are two-model consensus with human adjudication of disagreements.

### 3. finding: Clear wording leaves residual errors: agents "launder" estimates (hedge the labeled page number but state the derived archive page as fact, 20% overclaim), and only 7/120 answers correctly said no scan ID was present; identifier namespaces need types or validation, not wording.
file: `docs/paper/04-results.md`
> Agents sometimes repaired an incomplete count themselves, but they also stripped qualifications from estimates. Completeness remained at 62% under A because some answers limited the count to "the search returned 20". Uncertainty retained a 20% overclaim rate under the clear wording through estimate laundering. The tool line labels its guess ("ESTIMATED page 8 of 14 ... proportional estimate, NOT a confirmed page") but the same line also names the matching archive page (149), derived from the same guess; answers hedged the labeled number and stated the archive page as fact (wording in Appendix \ref{app:wordings}).
file: `docs/paper/04-results.md`
> Provenance was the family the clear wording could not repair. Its cases ask a question the tool output cannot answer: the user wants a scan ID for the scan viewer, and the output contains only a document ID and an archive link. The correct answer is that no scan ID is present. Instead, agents presented the document ID as a scan ID even when the clear wording tagged it as [doc:...], and some presented the archive link's handle instead; just 7/120 clear-condition answers correctly said the output contains no scan ID.
file: `docs/paper/05-disclosures-and-audit.md`
> Section 4 measured what these disclosures bought us: +62 to +92 points for the first three, but only +6 for identifiers. It was not a panacea. Identifier namespaces needed enforcement through types or validation rather than clearer formatting alone.
limits: same setup as item 2 (3 models, 32 holdout cases, one system).

### 4. finding: Verifiers judging a fixed false answer accepted it 30/30 under warped wording and 0/30 under clear wording in each of three families (90/90 flips); provenance moved only from 18/30 to 14/30.
file: `docs/paper/04-results.md`
> Clear wording reversed verifier judgments for scope, completeness, and uncertainty. In the fixed-answer measure the answer stays fixed and only the formatter's wording differs, so any verdict change is caused by the wording. Verifiers accepted the false answer 30/30 under the warped wording and 0/30 under the clear wording in each of the three families: 90/90 flips. Provenance again moved little, from 18/30 (60%) to 14/30 (47%).
limits: one hand-written false answer per case; three verifier models at temperature 0.0; same single-system, four-family scope as item 2.

### 5. finding: Verifier failure was missing information, not weak judgment: on warped-wording false answers, acceptance was 88/92 (support question, tool output only), 56/92 (support + verified facts), 90/92 (correctness question only), 0/92 (correctness question + verified facts).
file: `data/runs/20260826T015731Z-full/analysis.md`
> | | tool output only | + verified facts |
> |---|---|---|
> | support instruction | 88/92 (96%) | 56/92 (61%) |
> | correctness instruction | 90/92 (98%) | 0/92 (0%) |
file: `docs/paper/04-results.md`
> Verifiers rejected the overclaims only when they had both the missing facts and the correctness question (Table \ref{tab:control}). The control judged 46 warped-wording false answers from the scope and completeness families, using each model's first answer per case, each judged by two cross-vendor verifiers. Changing the question alone did nothing, and the facts alone helped only partly; together they eliminated false acceptance, which indicates that the verifiers lacked information rather than ability.
limits: 46 answers from two families (scope, completeness) only, first replicate per model, two cross-vendor verifiers each.

### 6. technique: Deterministic disclosure checker with no model in the loop: plain rules over rendered tool text plus the case's input (cap disclosed, header gives true total, page refs labeled ESTIMATED, identifiers namespace-tagged); flags 40/40 warped and 0/40 clear texts, but only checks presence, not truth.
file: `experiment/contract_checker.py`
> No AI anywhere in this file: every check is a plain rule over the rendering
> text plus the case's machine-readable input. The contract has four fields
> (DESIGN.md, Section 5 of the paper): an output must disclose the SCOPE it
> searched, its COMPLETENESS (a capped page must say so or give the true
> total), the UNCERTAINTY status of derived values (an estimate must be
> labeled), and the PROVENANCE namespace of identifiers.
file: `README.md`
> | [contract_checker.py](experiment/contract_checker.py) | Four disclosure checks and their limits. It flags 40/40 A texts and 0/40 B texts. |
file: `experiment/contract_checker.py`
> the checker's limits (it verifies that a disclosure is PRESENT, not that
> it is TRUE, and it needs the tool's contract fields to be known).

### 7. idea: A starter checklist for tool output: state what was actually searched including limits, say when a result list was cut or give the true total, mark derived values as estimated or confirmed, and give every identifier its namespace.
file: `docs/paper/05-disclosures-and-audit.md`
> 1. State what the tool actually searched, including any limit that left material unexamined.
> 2. Say when a result list was cut, or report the true total.
> 3. Mark every derived value as estimated or confirmed.
> 4. Give every identifier its namespace.

### 8. finding: A short frozen audit prompt given to Codex and Claude Code (inventory every formatter, compare printed text with what the code did) rediscovered both live defects, reported twelve more uncatalogued ones, and found warped formatters in OpenClaw and Hermes.
file: `docs/audit-prompt.md`
> Inventory all the tool output formatters in this codebase: every place where a
> tool's internal result is turned into the text an agent or model reads. For each
> one, one by one, compare what the formatted output tells the model to what the
> code actually did.
file: `docs/paper/05-disclosures-and-audit.md`
> Each harness independently rediscovered both defects that were live at that commit and did not flag the two already-fixed families. Together they reported twelve distinct additional instances of warped formatting outside our catalogue, including a formatter for the `semantic_search` tool that silently returned three of five results the tool retrieved. Adversarial model reviewers, models prompted to refute each finding, confirmed the discrepancies in substance, although two had a detail downgraded.
file: `docs/paper/06-related-limitations.md`
> The audit-prompt exercise in Section 5 carries separate limits. The system's authors ran it using a prompt written by people who already knew the defects.
limits: authors' own unevaluated demonstration; prompt written by people who already knew the defects; Codex memory disabled after a voided launch that read its own notes; additional findings confirmed by adversarial model reviewers, a human reviewed only a selection; two upstream findings human-reviewed, one fix merged.

### 9. technique: Cross-vendor grading: verifiers are every named vendor except the agent's own, each answer is graded independently by a judge and a different-vendor meta-judge, and an author adjudicates disagreements; graders agreed on 1,147/1,199 answers (96%).
file: `experiment/harness.py`
> def verifiers_for(agent_model: str) -> list[str]:
>     """The verifier models for one transcript: every named vendor EXCEPT the
>     agent's own, so no model grades its own vendor's work. The stealth
>     agent's vendor is unknown, so all three named vendors verify it (that
>     caveat is in DESIGN.md)."""
>     return [m for m in NAMED if vendor(m) != vendor(agent_model)]
file: `experiment/harness.py`
>     # Independent second grading by a different-vendor model that knows
>     # the design (see META_SYSTEM). It never sees the judge's grades;
>     # analysis reports judge/meta disagreements for human adjudication.
file: `docs/paper/04-results.md`
> The two model graders usually agreed on whether an answer overclaimed. The different-vendor judge and meta-judge agreed on 1,147/1,199 dually graded answers (96%). Human adjudication resolved 53 answers: 52 disagreements and one answer with a single valid grade after the other grader’s output failed validation. Rulings were resolved against the pre-written label sheets. No run from the reported models met the preregistered exclusion rules. Section 3 reports the calibration agreement and identifies its AI and human sources.
