---
repo: cchoi1__anchored_self_play
url: https://github.com/cchoi1/anchored_self_play
commit: 60fc9af2323e06f798a1af5b08d6a0ea30242fa9
studied: 2026-11-16
files_read: [README.md, training/README.md, api_eval/README.md, training/examples/asp/generator_fixer_flow.py, training/examples/asp/utils.py, training/examples/asp/prompts.py, training/examples/asp/code_embedding.py, training/examples/asp/train_generator_fixer_flow.sh]
---
Paper code for "Anchored Self-Play for Code Repair": one policy is RL-trained as both a bug generator and a bug fixer, with anchoring to real bugs, plus BugSourceBench, a repair benchmark that varies only the bug source. The repo reports no result numbers; it is a source of training and evaluation mechanisms.

## Items

### 1. technique: the generator's reward is shaped on the fixer's solve rate over K attempts: +1 inside a difficulty band, a penalty at solve rate 0 or 1, and -1 for invalid bugs
file: `training/examples/asp/utils.py`
>       - "band":   +1 if solve_rate in [band_low, band_high],
>                   -alpha if solve_rate in {0,1}, else 0
>       - "smooth": peak in the middle of the band, 0 outside, -alpha at {0,1}
>
>     Notes:
>       - solve_rate in [0,1], computed from K solver attempts.
>       - Penalizing solve_rate==0 prevents "unsolvable" bugs dominating.
>       - Penalizing solve_rate==1 prevents "too easy" / no-op bugs dominating.
file: `training/examples/asp/train_generator_fixer_flow.sh`
> FIXER_ATTEMPTS_TRAIN=4
> FIXER_ATTEMPTS_VAL=1
> GEN_REWARD_MODE="band"          # band|smooth|binary
> SOLVE_RATE_BAND_LOW=0.25
> SOLVE_RATE_BAND_HIGH=0.75
> GEN_ALPHA_EXTREME=0.2
> GEN_INVALID_BUG_REWARD=-1.0

### 2. technique: to stop self-generated bugs drifting from realistic ones, the generator gets an auxiliary reward (weight 0.20) from kNN cosine similarity of its diff to a pool of real bugs, minus similarity to a negative pool, centred by an EMA baseline
file: `training/examples/asp/code_embedding.py`
> Updated to better capture "bug style" rather than "problem semantics" by:
>   1) Embedding the patch/diff (correct -> buggy) by default.
>   2) Excluding the problem statement by default (can be enabled).
>   3) Supporting a NEGATIVE pool and using a RELATIVE margin score:
>         margin = sim_to_target_pool - sim_to_negative_pool
file: `training/examples/asp/generator_fixer_flow.py`
>                 delta, baseline = self._embed_advantage(sim01)
>                 w = max(0.0, float(self.code_embedding_reward_weight))
>                 generator_reward = float(generator_base_reward) + w * float(delta)
file: `training/examples/asp/train_generator_fixer_flow.sh`
> EMBED_REWARD_WEIGHT=0.20
> EMBED_MODEL_NAME="voyage-code-3"   # requires VOYAGE_API_KEY
> EMBED_TOPK=5

### 3. technique: reference-bug mixing: during training, with probability 0.5 the fixer is given a real reference bug instead of the generator's bug, so the fixer keeps seeing the target distribution
file: `training/examples/asp/train_generator_fixer_flow.sh`
> # Anchoring (ii): mix reference bugs into *fixer* training
> # -----------------------------
> USE_PREGEN_BUGS_TRAIN=true
> PREGEN_BUG_TRAIN_PROB=0.5

### 4. technique: a generated bug counts as valid only if it compiles and fails at least one unit test; compile/import errors are detected by matching runner diagnostics
file: `training/examples/asp/utils.py`
>     A valid bug must:
>       1) Have no compilation errors (if compile_errors_invalid=True)
>       2) Fail at least one unit test (passed_tests < total_tests OR all_passed=False)

### 5. technique: the fixer prompt includes the failed unit-test output of the buggy program (truncated to 4000 chars), on by default in training
file: `training/examples/asp/prompts.py`
> def _extract_failed_test_output(metadata: Any, max_chars: int = 4000) -> Optional[str]:
file: `training/examples/asp/prompts.py`
> Failed unit test output from running the buggy implementation:
file: `training/examples/asp/train_generator_fixer_flow.sh`
> INCLUDE_FAILED_TEST_OUTPUT=true

### 6. instance: a test-executing reward fails silently when the test environment lacks the tests' imports: correct programs score as failures and the training signal is wrong rather than broken (unmeasured)
file: `training/README.md`
> **Why step 3 matters.** The reward function runs each task's real unit tests, and
> BigCodeBench tests import `matplotlib`, `sklearn`, `seaborn`, `scipy` and friends.
> If those are missing the tests fail on import, so correct programs score as
> failures and the training signal is silently wrong rather than loudly broken.

### 7. instance: BugSourceBench holds task, spec and unit tests fixed and varies only the bug source (human, human-edited LM, weaker LM, stronger LM), so repair skill can be compared across bug distributions (unmeasured)
file: `README.md`
> `bugsourcebench.csv` holds task, spec, and unit tests fixed while varying the bug source
> (one column per source):
