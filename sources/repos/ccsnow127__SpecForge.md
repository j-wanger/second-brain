---
repo: ccsnow127__SpecForge
url: https://github.com/ccsnow127/SpecForge
commit: 5ed001d759fb5db408308c367e1ae25d238f31df
studied: 2026-11-16
files_read: [README.md, configs/default.yaml, prompts/diagnosis.txt, prompts/prescription.txt, prompts/codegen.txt, src/specforge/search.py, src/specforge/expansion.py, src/specforge/bandit.py, src/specforge/eligibility.py, src/specforge/pareto_archive.py, src/specforge/test_gen/validator/validator.py]
---
SpecForge searches for natural-language documentation of a Python module under which an LLM can regenerate code that passes the module's tests; the optimized doc is the artifact, meant as context for downstream coding agents. The repo reports no result numbers.

## Items

### 1. idea: documentation written for agents can be optimized by its effect: regenerate code from the doc alone, run tests, and refine the doc until regenerated code passes
file: `README.md`
> SpecForge is a documentation-optimization framework for module-level code generation. Given a Python module, SpecForge searches for a natural-language documentation under which an LLM can re-generate code that maximally passes the module's tests. The optimized documentation is itself the artifact: it serves as a behavioral interface between the source code and any downstream code-generation model.

### 2. technique: each refinement is two LLM calls: a diagnosis that compares reference vs generated code and test failures to state a hypothesis, then a prescription that rewrites the entity's doc with that hypothesis as the priority fix
file: `prompts/diagnosis.txt`
> Compare the reference implementation against the generated code. Identify all behavioral divergences that cause the test failures, then write a hypothesis describing what the documentation should say to prevent these bugs.
file: `prompts/prescription.txt`
> 2. The hypothesis tells you where the current documentation is MOST wrong. Fix that part with extra precision, but do NOT neglect other parts.
> 3. Preserve any existing correct details from the current documentation.
> 4. Write API-level documentation, NOT pseudocode or line-by-line algorithm transcriptions.

### 3. technique: W children per node (default 3) are diversified by giving each a different random half (ceil(n/2)) of the entity's failing tests
file: `src/specforge/expansion.py`
>     n = len(errors)
>     target = (n + 1) // 2  # ceil(n / 2)
file: `configs/default.yaml`
>   width: 3              # Width W: max attempts per entity at any node

### 4. technique: which entity to refine is chosen by a discounted UCB bandit (gamma 0.95) scored by (mean + exploration) times the entity's pass-rate gap, limited to unsolved entities whose callees are already solved or exhausted
file: `src/specforge/bandit.py`
>             exploration = self.C * sqrt(log(max(self.N_gamma, 1.0)) / s["n_gamma"])
>             score = (mean + exploration) * gap_e
file: `src/specforge/eligibility.py`
>         if call_graph.descendants(entity) <= resolved_for_topo:
>             eligible.append(entity)
file: `configs/default.yaml`
>   gamma: 0.95           # D-UCB discount factor (~20-step effective window)

### 5. technique: which node to expand is sampled from a Pareto archive over (entities solved, overall pass rate), weighted by how many entities each front node is best at; search stops at a 50-LLM-call budget
file: `src/specforge/pareto_archive.py`
>     def _dominates(self, a: "Node", b: "Node") -> bool:
>         sa, pa = len(a.solved_set), a.phi
>         sb, pb = len(b.solved_set), b.phi
>         return sa >= sb and pa >= pb and (sa > sb or pa > pb)
file: `configs/default.yaml`
>   budget: 50            # Total LLM-call budget B

### 6. technique: synthesized tests are run against the reference; a failing test first has its assertion values auto-patched to the reference's output and is kept if it then passes, otherwise discarded (README says only that failing tests are discarded)
file: `src/specforge/test_gen/validator/validator.py`
>                 # Test failed — try assertion auto-fix before discarding
file: `src/specforge/test_gen/validator/validator.py`
>                 # Could not fix — discard
file: `README.md`
> Every generated test is executed against the reference and discarded if it fails, so the surviving suite is correct by construction.
