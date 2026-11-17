---
repo: ScalingIntelligence__large_language_monkeys
url: https://github.com/ScalingIntelligence/large_language_monkeys
commit: ed2bdb06bcfcbda1ed7d9c2bff87c2db10c3ee78
studied: 2026-11-16
files_read: [README.md, commands.md, llmonk/utils.py, llmonk/generate/gsm8k.py, llmonk/generate/prompts.py, llmonk/evaluate/code_contests.py, llmonk/evaluate/code_contests_utils/execution_server.py, llmonk/evaluate/code_contests_utils/execution_server.Dockerfile, llmonk/evaluate/minif2f.py, llmonk/evaluate/math_datasets.py]
---
Code for the "Large Language Monkeys" paper on scaling inference compute by repeated sampling: it draws many samples per problem from a vLLM-served model and marks each one correct or not with an automatic verifier (answer match, unit tests, Lean proof checker). The repo reports no numbers itself, and it holds no coverage/pass@k computation; those are in the paper.

## Items

### 1. technique: Repeated sampling: each problem is sampled num_samples times in batches of n at temperature 0.6 and top_p 0.95, saved per problem as YAML, and every sample gets its own is_correct flag from a verifier, so coverage can be computed at any k afterwards.
file: `llmonk/utils.py`
>     num_samples = 2
>     batch_size = 2
>     top_p = 0.95
>     temperature = 0.6
file: `llmonk/generate/gsm8k.py`
>     for _ in tqdm(range(num_samples // batch_size), desc=f"Item {item['id']}"):
file: `README.md`
> - `is_correct`: a list of booleans indicating whether each sample is correct, `is_correct[i]` is True if and only if `samples[i]` is correct

### 2. technique: Lean proofs are verified tactic by tactic through LeanDojo with a 10-second timeout per tactic; a sample counts as correct only if the proof state reaches ProofFinished.
file: `llmonk/evaluate/minif2f.py`
>                 with Timeout(10):
>                     state = dojo.run_tac(state, step)
file: `llmonk/evaluate/minif2f.py`
>         correct = state == "Finished"

### 3. technique: Generated code is verified in a separate Dockerised execution server that runs each program under a `ulimit -v` memory cap and a subprocess timeout; the client retries failed calls 3 times with exponential backoff.
file: `llmonk/evaluate/code_contests_utils/execution_server.py`
>                 cmd = f"ulimit -v {memory_limit_kb} && python {code_file_name}"
file: `llmonk/evaluate/code_contests.py`
> NUM_RETRIES = 3
> RETRY_BACKOFF = 3
file: `llmonk/evaluate/code_contests.py`
>                 time.sleep(RETRY_BACKOFF**i)
