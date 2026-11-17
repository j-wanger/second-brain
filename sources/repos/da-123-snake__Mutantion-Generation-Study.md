---
repo: da-123-snake__Mutantion-Generation-Study
url: https://github.com/da-123-snake/Mutantion-Generation-Study
commit: 87f4c5ebcfe22aaf02a61f3824cb2371902c0440
studied: 2026-11-16
files_read: [README.md, model.py, generate.py, function.py, test.py, count_num.py, coup.py, type/all_type.json, type/GPT4o_type.json, type/non-compile-type/GPT4o-non-type.json, ConDefects-main/README.md]
---
Research artifact for an empirical study of LLM-generated mutants (GPT-3.5, GPT-4o, GPT-4o-mini, DeepSeek, CodeLlama, StarChat) against traditional tools (PIT, Major, LEAM, mBERT) on Defects4J and ConDefects, scored by compilability, test outcomes and coupling to real faults. Result data live on an external drive, not in the repo.

## Items

### 1. technique: Structured-output prompting for code edits: original method as context, six few-shot precode/aftercode pairs, a fixed JSON schema, regex-extract the first [...] block, json.loads it, retry up to 3 calls on any failure. The failure counter checks num>=5 and so never fires.
file: `function.py`
>         Above is the original code. your task is to generate %s mutants in original code(notice:mutant refers to mutant in software engineering, i.e. making subtle alterations to the original code) in :
file: `function.py`
>         for tem in range(3): 
>             try:
>                 generated_text = llm._call(prompt)
>                 pattern = r'\[.*\]'
>                 generated_text = re.findall(pattern,generated_text,re.DOTALL)
>                 try:
>                     mu=json.loads(generated_text[0])
file: `function.py`
>         if num>=5:
>             fail+=1

### 2. technique: Ground model-proposed edits back in the source: the model's reported line number is overwritten by searching the surrounding window for the line containing its "precode" string, so the edit lands where the quoted code actually is.
file: `function.py`
>                         for k in range(num_lines):
>                             if mu[i]['precode'] in liness[start_line+k-1]:
>                                 mu[i]['line']=start_line+k

### 3. technique: Execution-gated validation of generated code: apply each edit to the file, compile with Defects4J, run the test suite under a 500-second timeout, record failing tests, and always restore the original file.
file: `test.py`
>             cmd = 'defects4j compile -w defects4j_fixed/%s/%s_%s_fixed' % (project,project,i+1)
file: `test.py`
>                         test_cmd='timeout 500 defects4j test -w defects4j_fixed/%s/%s_%s_fixed' % (project,project,i+1)
file: `test.py`
>                 open(filepath, "w").write(oricode)

### 4. technique: Score generated artifacts against real faults rather than only pass/fail: compare the tests a mutant breaks with the bug's trigger tests and classify the match as strong, strong-plus-additional, partial, or partial-plus-additional coupling.
file: `coup.py`
> def Strong(fail_tests, triggers_tests):
>     if fail_tests == triggers_tests:
>         return True
>     return False
file: `coup.py`
> def Partial_Additional(fail_tests, triggers_tests):

### 5. idea: Benchmarks whose code predates LLM training may be in training data and give optimistically biased scores; evaluate on faults collected after the training window, selectable by time window.
file: `ConDefects-main/README.md`
> The code in existing widely-adopted benchmarks for these tasks was written before the the bloom of LLMs and may be included in the training data of existing popular LLMs, thereby suffering from the threat of data leakage, leading to misleadingly optimistic performance metrics.
file: `ConDefects-main/README.md`
> We also provide interfaces for selecting subsets based on different time windows and coding task difficulties.
