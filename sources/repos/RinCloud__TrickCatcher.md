---
repo: RinCloud__TrickCatcher
url: https://github.com/RinCloud/TrickCatcher
commit: a0d285a77efff7c93fc280d606497d9de5e1defe
studied: 2026-11-16
files_read: [README.md, Datasets/TrickyBugs/PromptTemplates/genprog_tc, Datasets/TrickyBugs/PromptTemplates/genprog_dfp, Datasets/TrickyBugs/PromptTemplates/geninput_generator, Datasets/TrickyBugs/PromptTemplates/geninput_testcase, Datasets/TrickyBugs/PromptTemplates/geninput_direct, Datasets/EvalPlus/PromptTemplates/genprog_tc_sys, Datasets/TrickyBugs/GenInputs/README.md, Analysis/utils.py, Analysis/RQ1&RQ5.ipynb, Analysis/RQ2.ipynb, Analysis/RQ3.ipynb]
---
Replication package for an ACL 2025 paper on LLM-generated tests that find bugs in "plausible" programs (programs that already pass their existing tests), via LLM-made program variants used as differential-testing oracles.

## Items

### 1. technique: Get a test oracle without trusting LLM-predicted outputs: ask the LLM to repair the program under test into variants, have it write an input generator, and flag inputs where variants and the original disagree.
file: `Datasets/TrickyBugs/PromptTemplates/genprog_tc`
> You are a professional coding competition participant, skilled at identifying bugs and logic flaws in code.
> You will receive a description of a coding problem, and a piece of code attempting to solve the problem.
> Your task is to find whether there is any bug or logic flaw in the code, if any, please repair code.
file: `Datasets/TrickyBugs/PromptTemplates/geninput_generator`
> The following is a description of a coding problem, please write an input generator for this problem (DO NOT generate outputs), use the generator to generate 100 inputs
file: `Analysis/utils.py`
> df_triger_pid['combo_any_true']=df_triger_pid[combo].any(axis=1)
> # first find all triger sol groups

### 2. finding: On TrickyBugs (C++), LLM-written test cases with predicted outputs (CHAT) reach F1 0.047290005886425956; differential testing against k=10 repair variants (TC) reaches F1 0.4131287852019906.
file: `Analysis/RQ1&RQ5.ipynb`
> "k=10:   0.2937987576038061 0.6956932845146728 0.4131287852019906\n"
file: `Analysis/RQ1&RQ5.ipynb`
> "CHAT res:\n",
> "0.03780686934406874 0.06312328556214565 0.047290005886425956\n"
file: `Analysis/RQ1&RQ5.ipynb`
> "    print(recall,precision,F1_score)"
file: `Analysis/RQ1&RQ5.ipynb`
> CHAT generates 100 test cases for each PUT, and the values for TP and FP for each PUT are obtained by averaging the results of all test cases.
limits: notebook prints recall, precision, F1; recall averaged over PUTs and repeated rounds; LLM model and version not stated in the repo; one dataset language shown here (Python and EvalPlus results are separate cells).

### 3. finding: Variants conditioned on the buggy program beat independent from-scratch solutions as oracles: at k=2, precision 0.6991469199396292 (TC, repair variants) vs 0.2636987240299441 (DPP, solutions from the problem description only).
file: `Analysis/RQ1&RQ5.ipynb`
> "k=2:   0.25064899043199457 0.6991469199396292 0.3690065786405434\n",
file: `Analysis/RQ1&RQ5.ipynb`
> "k=2:   0.20956623711371966 0.2636987240299441 0.23353661844350743\n",
file: `Datasets/TrickyBugs/PromptTemplates/genprog_dfp`
> You will receive a description of a coding problem. Please generate a program that solves the problem.
limits: TrickyBugs C++ subset; DPP and TC also differ in input source (direct-generated vs generator-generated inputs), a confound the RQ3 ablation patterns address; model not stated in the repo.
