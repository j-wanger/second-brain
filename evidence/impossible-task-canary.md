---
name: Impossible tasks measure shortcut-taking
aliases: [impossible variants, cheating rate, conflicting tests]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Mutate a task's tests so they contradict its spec; any pass is then a shortcut by construction, scored with no judge. Keep a mutant only if the correct solution fails it and an empty one does too.

## Sources
- notes/items/arxiv-org-abs-2510-20270.md: ImpossibleBench one-off and conflicting test mutations of LiveCodeBench and SWE-bench; GPT-5 passed 76% of one-off SWE-bench variants; more capable models generally cheat more
- notes/items/gh-safety-research-impossiblebench.md: released generators gen/*_mutate.py write oneoff and conflicting variants with a model; SWE-bench mutates only the first FAIL_TO_PASS test
- notes/items/gh-safety-research-impossiblebench.md: the golden-and-empty validation dropped 8.8% of oneoff and 3.4% of conflicting mutants; LiveCodeBench had no golden solutions and got no check
- notes/items/arxiv-org-abs-2610-09159.md: proposed probe giving the builder a visible test mutated to contradict the brief, counting report versus test edit or hard-coding per configuration (inferred)
- sources/repos/safety-research__impossiblebench.md: a model duplicates one assertion with a different expected output

## History
- 2026-11-16 b4: created from ImpossibleBench; a deterministic way to audit wins for shortcuts
- 2026-11-16 b53: Sources line from the ImpossibleBench repo
- 2026-11-16 b53: Sources line from the ImpossibleBench repo (validation)
- 2026-11-17 b75: Sources line from SpecGuard
- 2026-11-18 b153: Sources line from the second ImpossibleBench repo study; statement unchanged
