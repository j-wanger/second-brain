---
repo: ExpertiseModel__MuTAP
lens: coverage
---
## Items

### technique: MuTAP's functional-repair step rewrites a failing generated assertion by running the program under test on the assertion's input and pasting its printed output in as the new expected value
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
