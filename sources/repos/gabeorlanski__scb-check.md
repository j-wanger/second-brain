---
repo: gabeorlanski__scb-check
url: https://github.com/gabeorlanski/scb-check
commit: a8618228939def726c2ec48b354693e5aa1999d5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, CHANGELOG.md, docs/index.md, docs/architecture.md, docs/development.md, agent_docs/code-simplification.md, src/scb_check/reporting/score.py, src/scb_check/tree_walking/models.py, src/scb_check/tree_walking/directives.py, src/scb_check/pipeline.py, src/scb_check/resources/slop_rules/defensive.yaml]
---
A static-analysis CLI that scores a codebase for "slop" (verbosity) and complexity concentration (erosion), the metrics of the SlopCodeBench paper on code quality degradation in agent-written code. Useful as a deterministic quality gate for coding-agent output; it reports scores, not benchmark results.

## Items

### 1. technique: Verbosity score is the union (not sum) of lines flagged by clone detection, ast-grep slop rules and structural rules, intersected with real source lines and divided by total SLOC.
file: `docs/architecture.md`
> That union is intersected with `SLOC`, then divided by total `SLOC`. A line flagged by more than one source counts once.
file: `src/scb_check/reporting/score.py`
>         total += len(clone_lines | ast_lines | structural_lines)

### 2. technique: Erosion score is the share of function mass (complexity * sqrt(sloc)) held by functions with cyclomatic (or cognitive) complexity above 10, measuring how much code sits in overly complex functions.
file: `docs/architecture.md`
> - `mass = cyclomatic_complexity * sqrt(sloc)`
> - high-complexity functions have `cyclomatic_complexity > 10`
file: `src/scb_check/tree_walking/models.py`
>         return self.cyc_complexity * math.sqrt(self.sloc)

### 3. technique: Defensive-code slop rules flag functions with 3+ isinstance-raise checks, None-return guards or try/except blocks, and only report a rule when it hits a minimum count per file.
file: `src/scb_check/resources/slop_rules/defensive.yaml`
> message: "Function body runs 3+ `if not isinstance(...): raise` checks; these are boundary validations leaking into core logic."
> metadata:
>   weight: 1
>   category: slop
>   min_file_count: 2
file: `src/scb_check/pipeline.py`
>         if hit.rule_id not in thresholds
>         or counts[(hit.rule_id, hit.file)] >= thresholds[hit.rule_id]

### 4. technique: A `# scbc boundary` comment inside a function marks it as an input-validation boundary and hides defensive-pattern findings there, so validation is allowed at edges but flagged in core logic.
file: `README.md`
> Boundary directives must be inside the function body, after the `def` line. By default, ast-grep findings inside that function are hidden, and informational ast-grep rules are omitted.
file: `src/scb_check/tree_walking/directives.py`
> _BOUNDARY_DIRECTIVE_RE = re.compile(r"^scbc\s+boundary(?:[:\s].*)?$")

### 5. instance: Layered agent instructions: a root AGENTS.md points to per-directory AGENTS.md files whose rules override what an agent would infer from surrounding code, and docs must change in the same commit as behavior. (unmeasured)
file: `AGENTS.md`
> The package splits into three layers. Before editing in one, read its `AGENTS.md` — those rules win over anything inferred from surrounding code.
file: `AGENTS.md`
> Keep these docs up to date. When behavior, scoring, CLI contracts, source directives, tree walking, structural rules, reporting, or extension points change, update the relevant guide in the same commit.
