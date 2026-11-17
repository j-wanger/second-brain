---
repo: microsoft__codamosa
url: https://github.com/microsoft/codamosa
commit: f20b506bbcc31159fd0e5c323ecf8940534d212f
studied: 2026-11-16
files_read: [README.md, replication/README.md, pynguin/generation/algorithms/codamosastrategy.py, pynguin/languagemodels/model.py, pynguin/languagemodels/outputfixers.py, pynguin/analyses/seeding.py, pynguin/configuration.py, pynguin/generator.py]
---
CodaMOSA is a search-based Python unit-test generator (built on Pynguin) that calls a code LLM only when the evolutionary search stalls on a coverage plateau, then feeds the LLM's tests back into the search population.

## Items

### 1. technique: Invoke the LLM only on a stall: after max_plateau_len (default 25) search iterations with no new covered goals, run one LLM-targeted step (default 10 seeds) instead of a normal evolution step.
file: `pynguin/generation/algorithms/codamosastrategy.py`
>             if its_without_update > self._plateau_len:
>                 its_without_update = 0
>                 self.evolve_targeted(self.create_test_suite(self._archive.solutions))
>             else:
>                 self.evolve()
file: `pynguin/configuration.py`
>     max_plateau_len: int = 25
>     """The number of iterations to let go on before trying to do LLM Seeding"""
file: `pynguin/configuration.py`
>     num_seeds_to_inject: int = 10
>     """Number of seeds to query the OpenAI model for"""

### 2. technique: Exponential backoff on unproductive LLM calls: if an LLM-targeted step adds no test to the population, the plateau length before the next LLM call is doubled to limit wasted queries.
file: `pynguin/generation/algorithms/codamosastrategy.py`
>         if not added_tests:
>             # If we were unsuccessful in adding tests, double the plateau
>             # length so we don't waste too much time querying codex.
>             self._plateau_len = 2 * self._plateau_len

### 3. technique: Choose what to prompt for by measured gaps: each callable is sampled with probability proportional to 1 - covered/total of its source lines under the current suite, falling back to uniform when all are covered.
file: `pynguin/analyses/seeding.py`
>                     if total > 0:
>                         ordered_selection_probabilities.append(1 - (covered / total))
>                     else:
>                         ordered_selection_probabilities.append(0)

### 4. technique: Prompt packing under a fixed budget: a char-class heuristic approximates tokens; the whole module source is sent if under 4000-200 tokens, else the lines preceding the target end greedily; stop sequences cut generation after one test.
file: `pynguin/languagemodels/model.py`
>         # TODO(ANON): make configurable; adding a fudge factor
>         self._max_query_len = 4000 - 200
file: `pynguin/languagemodels/model.py`
>         # Otherwise greedily take the lines preceding the end line
file: `pynguin/languagemodels/model.py`
>         "max_tokens": 200,
>         "temperature": self._temperature,
>         "stop": ["\n# Unit test for", "\ndef ", "\nclass "],
file: `pynguin/languagemodels/model.py`
>         # We want to stop the generation before it spits out a bunch of other tests,
>         # because that slows things down

### 5. technique: Repair truncated LLM code by recursively cutting lines from the first syntax error until the output parses, so a completion cut off by the token limit is still usable.
file: `pynguin/languagemodels/outputfixers.py`
>     try:
>         ast.parse(result)
>         return result
>     except SyntaxError as e:
>         line_to_rm = e.lineno
>         lines = result.split("\n")
>         if line_to_rm is None or line_to_rm >= len(lines):
>             return fixup_result("\n".join(lines[:-1]))
>         else:
>             return fixup_result("\n".join(lines[:line_to_rm]))

### 6. technique: Record-and-replay of LLM generations: every completion is appended to codex_generations.py, and a file-backed mock model can replay them so runs are reproducible without API access or a retired model.
file: `pynguin/generator.py`
>             model.languagemodel = model.FileMockedModel(
>                 config.configuration.codamosa.replay_generation_from_file
>             )
file: `replication/README.md`
> If you do not have access to an OpenAI authorization key, you can use the `--replay` argument with a suitable input. The expected format is that of a `codex_generations.py` file, as can be found in one of the CodaMOSA or CodexOnly runs in the `final-exps` directory of the [CodaMOSA dataset](https://github.com/microsoft/codamosa-dataset). 

### 7. instance: Generated code that exercises the system under test runs in a Docker sandbox because random test generation may damage the file system. (unmeasured)
file: `replication/README.md`
> *A.* MOSA and CodaMOSA, as random testing algorithms, may cause damage to the file system we are running them in. Thus, we sandbox the runs in a docker container, as was done to evaluate MOSA in Pynguin. The other docker container contains the main experimental benchmarks.
