---
repo: Amocy-Wang__MUTGEN
url: https://github.com/Amocy-Wang/MUTGEN
commit: 69dd37ddfab16b8c5efd22117dc3d213ab05418d
studied: 2026-11-16
files_read: [README.md, HumanEval-Java_fromscratch/runeach.sh, scripts/noplan_parsePITestReport.py, mutahunter/core/prompt_factory.py, mutahunter/core/unit_test_gen.py, mutahunter/core/unit_test_gen_with_mutants.py, mutahunter/core/templates/test_generation/test_generator_system.txt, mutahunter/core/templates/test_generation/test_generator_user.txt, mutahunter/core/templates/test_generation/fix_assert_system.txt, mutahunter/core/templates/test_generation/fix_assert_user.txt, mutahunter/core/templates/test_generation/fix_comp_system.txt, mutahunter/core/templates/test_generation/fix_comp_user.txt, mutahunter/core/templates/mutant_generation/mutator_system.txt, mutahunter/core/templates/mutant_generation/mutator_user.txt, mutahunter/core/templates/mutant_generation/analyzer_user.txt]
---
Replication package for MUTGEN, LLM unit-test generation for Java (HumanEval-Java) guided by surviving mutants from PITest, built on the Mutahunter framework. No result numbers are in the repo.

## Items

### 1. technique: Surviving mutants from a PITest report are listed in the test generator prompt, each with the mutated code extracted by an LLM, plus an instruction that new tests must look very different from existing ones.
file: `scripts/noplan_parsePITestReport.py`
> output = "Analyze the live mutant to think how to find the defects, the generated test cases must look very different with the existing ones.\n"
file: `scripts/noplan_parsePITestReport.py`
>             mutation_cells = row.find_all("p", class_=["NO_COVERAGE", "SURVIVED"])

### 2. technique: Failed generated tests are repaired with prompts chosen by error type (compilation vs assertion), and duplicate-method errors are fixed deterministically by renaming, with no LLM call.
file: `mutahunter/core/unit_test_gen.py`
>                     pattern = r"method\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\([^()]*\)\s+is already"
>                     match = re.search(pattern, str(err_test["error_message"]))
>                     if match:
>                         method_name = match.group(1).strip()
>                         new_method_name = "dedul_" + method_name
file: `mutahunter/core/unit_test_gen.py`
>         if "COMPILATION ERROR" in errmsg:
>             fixprompt_sysclass = self.prompt.fix_comp_system_prompt
>             fixprompt_usrclass = self.prompt.fix_comp_user_prompt
>         else:
>             fixprompt_sysclass = self.prompt.fix_assert_system_prompt
>             fixprompt_usrclass = self.prompt.fix_assert_user_prompt

### 3. technique: The assertion-repair prompt limits the model to changing only the assertion name or its parameters, using the observed actual value or swapping assertTrue/assertFalse.
file: `mutahunter/core/templates/test_generation/fix_assert_user.txt`
> You are processing assertion failures, i.e., without any compilation errors, please match only one of these guidelines and then try to correct the failed tests according to the given error messages. Do not introduce extra function invocations or assertions, that is, only modify the assertion function name or its parameters as needed.

### 4. technique: Each generated test is merged into the test file, syntax-checked, and run; failing tests are reverted and their error message kept for the next prompt; in the mutant mode a passing test is accepted only if it kills its target mutant, otherwise it is recorded as weak.
file: `mutahunter/core/unit_test_gen_with_mutants.py`
>                 if result.returncode == 0:
>                     logger.info(f"Mutant {mutant['id']} survived")
>                     self.weak_unit_tests.append(
file: `mutahunter/core/unit_test_gen.py`
>                     self._handle_failed_test(result, new_test_code)
>                     FileUtils.revert(self.config.test_file_path)
