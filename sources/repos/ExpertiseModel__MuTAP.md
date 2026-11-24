---
repo: ExpertiseModel__MuTAP
url: https://github.com/ExpertiseModel/MuTAP
commit: 57c38c0c13df2c4d2b5714491e2c67a6d0463928
studied: 2026-11-16
files_read: [README.md, prompt_example.txt, utils/few_shot_template.txt, MuTAP/generate_test_oracle.py, MuTAP/augmented_prompt.py, MuTAP/Sematic_err_correction.py, MuTAP/greedy_test_generator.py, MuTAP/Mutation_Score.py]
---
MuTAP is the research code for an LLM unit-test generator (Codex, Llama-2-chat) that repairs generated tests, scores them by mutation testing, and re-prompts the model with surviving mutants to get tests that kill them. The repo reports no numbers itself (results are in the paper and an xlsx), so the items are mechanisms.

## Items

### 1. technique: Use an execution oracle's failures as feedback: each mutant that survives the test suite is put in a new prompt next to the original code, telling the model the previous test cannot detect this change and asking for a new test.
file: `MuTAP/augmented_prompt.py`
> The pervious test case cannot detect the change in the following code snippet.
> ```python
> {mutant}
> ```
> Generate a new test case to test the fault in pervious code.
file: `MuTAP/augmented_prompt.py`
>         if row['MS'] <1 and row['is_problematic'] != 2:

### 2. technique: Syntax repair in two stages: re-prompt the model to fix the last line up to 3 times while `ast.parse` fails, then fall back to deterministically cutting the output at the reported error line.
file: `MuTAP/generate_test_oracle.py`
>     while synxtaxCheck(function_to_correct) and rep>0:
>         synx_LLMs = 1
>         print("syntax error:", rep) 
>         model_output = call_LLMs(syn_prompt,"#</test>",20)
file: `MuTAP/generate_test_oracle.py`
>     if synxtaxCheck(function_to_correct):
>         synx_split= 1
>         function_to_correct = synxtaxfixer(function_to_correct)
file: `MuTAP/generate_test_oracle.py`
>     correct_function, synx_LLMs, synx_split = check_test_oracle_synx(function_to_correct, 3)

### 3. technique: Cheap output-shape retries: a completion that is empty or contains no `assert` is resampled, with separate budgets of 2 reruns for each condition, at temperature 0.8.
file: `MuTAP/generate_test_oracle.py`
>     temperature: float = 0.8,  
>     reruns_if_empty: int = 2,  
>     reruns_no_assert: int = 2, 
file: `MuTAP/generate_test_oracle.py`
>     if reruns_no_assert>0 and not re.search('assert', explanation_completion):

### 4. technique: "Functional repair" runs each generated assertion alone against the program and, when it fails, rewrites its expected value to whatever the program actually prints, which assumes the program under test is correct.
file: `MuTAP/Sematic_err_correction.py`
>             code_to_test = code +"\n" + "print("+ input.lstrip(' ')+")"
file: `MuTAP/Sematic_err_correction.py`
>                 if equal == 0:
>                     final_test += "    assert " + input + "is " + output
>                 else:
>                     final_test += "    assert " + input + "== " + output

### 5. technique: Greedy minimization of the generated test set: each assertion is run against every mutant and only assertions that kill at least one are kept, ranked by kills, to keep mutation score while cutting assertion count.
file: `MuTAP/greedy_test_generator.py`
>     It then runs each assertion on each script and records the number of times the assertion passed or
>     failed.
>     Finally, the function returns a list of the assertions that failed the most number of times across all
>     the scripts. The returned list is sorted in descending order of the number of failed assertions.
file: `MuTAP/greedy_test_generator.py`
>         k: v for k, v in assert_dict.items() if v["assertion_failed_score"] > 0

### 6. technique: MuTAP's functional-repair step rewrites a failing generated assertion by running the program under test on the assertion's input and pasting its printed output in as the new expected value
file: `MuTAP/Sematic_err_correction.py`
>             if result.returncode == 0:
>                 output = result.stdout.decode("utf-8")
>                 if equal == 0:
>                     final_test += "    assert " + input + "is " + output
>                 else:
>                     final_test += "    assert " + input + "== " + output
>
>             else:
>                 final_test += assert_lst[i]
file: `README.md`
> ## 2. Functional repair
> `semantic_err_correction.py` repairs the functional errors in assertions.
decision: verification/9 (mechanism): Repairs the oracle, the stage where generated tests fail last, by execution rather than by the model, and shows that this repair inherits whatever the program does.
