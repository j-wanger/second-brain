---
repo: codeintegrity-ai__mutahunter
url: https://github.com/codeintegrity-ai/mutahunter
commit: 97221a1aedca8a8e92bf67843903af26cacab5b7
studied: 2026-11-16
files_read: [README.md, examples/java_maven/readme.md, src/mutahunter/core/templates/mutant_generation/mutator_system.txt, src/mutahunter/core/templates/mutant_generation/mutator_user.txt, src/mutahunter/core/templates/utils/yaml_fixer_user.txt, src/mutahunter/core/llm_mutation_engine.py, src/mutahunter/core/controller.py, src/mutahunter/core/io.py, src/mutahunter/core/runner.py, src/mutahunter/core/router.py, src/mutahunter/core/prompt_factory.py, src/mutahunter/core/analyzer.py]
---
A small LLM-based mutation-testing tool: an LLM proposes single-line code mutants for one source file, each mutant is applied and the user's test command is run to see whether the tests catch it. Relevant here as a compact generate-then-verify loop where deterministic checks (parser, tests) judge LLM output.

## Items

### 1. technique: LLM proposals are gated by cheap deterministic checks before the expensive one: each mutant line is spliced in, parsed with tree-sitter and rejected on any parse error, and only then is the test suite run.
file: `src/mutahunter/core/io.py`
> applied_mutant = FileOperationHandler.apply_mutation(source_code, mutant_data)
> if not FileOperationHandler.check_syntax(source_file_path, applied_mutant):
> raise SyntaxError("Mutant syntax is incorrect.")
file: `src/mutahunter/core/io.py`
> tree = parser.parse(bytes(source_code, "utf8"))
> return not tree.root_node.has_error

### 2. technique: Test outcome as the oracle: a mutant is run with a 30-second timeout, the original file is backed up and always restored, and the return code classifies it (0 survived, 1 killed, timeout or other code unexpected).
file: `src/mutahunter/core/runner.py`
> timeout=30,
file: `src/mutahunter/core/runner.py`
> finally:
> self.revert_file(module_path, backup_path)
file: `src/mutahunter/core/controller.py`
> if result.returncode == 0:
> logger.info(f"🛡️ Mutant survived 🛡️\n")

### 3. technique: Baseline gate before evaluation: the test command must pass on the unmodified code (dry run) before any mutant is tested, so failures can be attributed to the mutation.
file: `src/mutahunter/core/runner.py`
> result = self._run_test_command(self.test_command)
> if result.returncode != 0:
> raise Exception(
> "Tests failed. Please ensure all tests pass before running mutation testing."

### 4. technique: Structured-output repair loop: if the model's YAML fails to parse, the content and the parser error are sent back for a fix, up to MAX_RETRIES = 2 attempts, then it falls back to an empty mutant list instead of failing.
file: `src/mutahunter/core/llm_mutation_engine.py`
> MAX_RETRIES = 2
file: `src/mutahunter/core/llm_mutation_engine.py`
> response = self.fix_format(e, response)
file: `src/mutahunter/core/llm_mutation_engine.py`
> return {"mutants": []}

### 5. technique: Line-addressable context: source is sent with "N: " line prefixes so the model can return a line_number for each edit, with an instruction not to echo the numbers and to make single-line edits only; edits are applied by line replacement.
file: `src/mutahunter/core/llm_mutation_engine.py`
> numbered_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]
file: `src/mutahunter/core/templates/mutant_generation/mutator_user.txt`
> 5. Do not include manually added line numbers in your response.
> 6. Generate single-line mutations only.

### 6. instance: Prompt and code disagree: the system prompt tells the model to read a provided AST, and the user template has an optional AST block, but the engine never passes an ast variable, so the model gets no AST. (unmeasured)
file: `src/mutahunter/core/templates/mutant_generation/mutator_system.txt`
> Use the provided Abstract Syntax Tree (AST) for context. Read the AST before mutating.
file: `src/mutahunter/core/llm_mutation_engine.py`
> "language": language,
> "numbered_src_code": numbered_src_code,
> "maximum_num_of_mutants_per_function_block": 2,

### 7. technique: Per-run cost accounting via a provider-library success callback that sums each response's cost, reported with the run summary.
file: `src/mutahunter/core/router.py`
> response_cost = kwargs.get("response_cost", 0)
> self.total_cost += response_cost
file: `src/mutahunter/core/controller.py`
> total_cost=self.router.total_cost,
