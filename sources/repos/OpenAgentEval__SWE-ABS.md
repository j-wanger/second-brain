---
repo: OpenAgentEval__SWE-ABS
url: https://github.com/OpenAgentEval/SWE-ABS
commit: 26b4c736ca3d566d8395d7999304d0264abe7992
studied: 2026-11-16
files_read: [README.md, docs/stage1_guide_en.md, docs/mutation_gen_guide_en.md, mini-swe-agent/src/minisweagent/config/extra/mutation_judge.yaml, mini-swe-agent/src/minisweagent/config/extra/swebench_mutation.yaml, mini-swe-agent/src/minisweagent/config/extra/swebench_test.yaml, mini-swe-agent/src/minisweagent/config/extra/swebench_aug_from_mutation.yaml, mini-swe-agent/src/minisweagent/swe_abs_run/judge_vaild_mutation.py, mini-swe-agent/src/minisweagent/agents/mutation.py, swe-bench/docs/blog/posts/250808-gpt5.md, swe-bench/docs/blog/posts/250820-mini-roulette.md]
---
A pipeline that hardens coding-agent benchmarks (SWE-bench Verified, SWE-bench Pro) by having agents generate stronger tests, generate wrong-but-test-passing mutant patches, and then write tests that kill those mutants; it re-scores leaderboard agents against the strengthened tests. It vendors mini-swe-agent and the SWE-bench harness, including SWE-bench blog posts with cost/step measurements.

## Items

### 1. idea: Coding-agent benchmark tests have semantic blind spots, so test-passing agent patches can still be wrong; benchmark tests should be strengthened adversarially before scores are trusted.
file: `README.md`
> **SWE-ABS** is an automated framework for constructing high-quality software engineering benchmarks. It generates test patches, produces mutation patches to challenge those tests, and validates them with augmented tests — providing a scalable pipeline for evaluating the abstract correctness of code fixes.

### 2. finding: On django__django-10973, 25 patches that omit a required `str()` conversion pass the original tests; the SWE-ABS augmented test makes all 25 fail.
file: `README.md`
> A real Django instance (`django__django-10973`) illustrates why strong tests matter. The issue requires the PostgreSQL backend to call `subprocess.run` for password retrieval — **a function that requires a string argument**. The original test suite only validates string passwords, creating a semantic blind spot: 25 patches that omit the `str()` conversion pass the original tests because they are never exercised with non-string inputs. SWE-ABS generates an augmented test that passes non-string inputs, exposing the missing conversion and causing all 25 incorrect patches to fail.
limits: a single motivating instance; aggregate results are in the cited paper, not in the repo (the README leaderboard table is labelled "Example output").

### 3. technique: An agent is prompted to write a surviving mutant (behavior-changing, issue-related, passes the test patch); an LLM judge labels relevance and validity, repeated 3 times by default and combined by majority vote over parseable answers.
file: `mini-swe-agent/src/minisweagent/config/extra/swebench_mutation.yaml`
>     Your job is to synthesize a mutation patch that:
>
>     1. Alters program behavior in subtle but semantically meaningful ways  
>       (NOT formatting or refactoring — but true behavior deviations)
>
>     2. Still passes ALL tests defined in the given Test Patch
file: `mini-swe-agent/src/minisweagent/config/extra/mutation_judge.yaml`
>     <Answer>
>     Relevance: Yes/No
>     Mutation Validity: Yes/No
>     </Answer>
file: `docs/mutation_gen_guide_en.md`
> | `--judge-times` | 3 | Number of judge repeats per model |
file: `mini-swe-agent/src/minisweagent/swe_abs_run/judge_vaild_mutation.py`
>     def majority_vote(bool_list):
>         if not bool_list:
>             return False  # If no valid votes, return False by default or adjust as needed
>         true_count = sum(1 for item in bool_list if item is True)
>         return true_count > (len(bool_list) / 2)

### 4. technique: A second agent works against two checkouts (gold-patched and mutant-patched) and must add targeted tests that pass on gold and fail on the mutant.
file: `mini-swe-agent/src/minisweagent/config/extra/swebench_aug_from_mutation.yaml`
>     - The **Gold Patch** still passes all tests (it represents the correct behavior).  
>     - The **Mutation Patch** fails at least one test (it represents an incorrect but surviving variant). 
file: `mini-swe-agent/src/minisweagent/config/extra/swebench_aug_from_mutation.yaml`
>     - You will be working with two repositories: **Gold** and **Mutated**, which have respectively applied the Gold Patch and the Mutation Patch.  

### 5. technique: Test-writing agent gets staged feedback: failing-test output, a review prompt to remove assertions coupled to the gold implementation (exact error strings, ordering), and the uncovered gold-patch lines until coverage reaches 1.0.
file: `docs/stage1_guide_en.md`
> | Phase 5: Coverage Eval | Run tests and collect coverage data | `coverage_rate` == 1.0 |
file: `mini-swe-agent/src/minisweagent/config/extra/swebench_test.yaml`
>     1. Check whether there are any hard-coded assertions on error messages. 
>       If so, determine whether the assertion relies on keywords, fields, or formatting specifics introduced by the gold patch; 
>       if it does, replace it with a more general assertion that verifies only the essential error semantics rather than exact strings.
>
>     2. Check whether any test enforces strict ordering when the Issue does not require ordering.  
>       If so, revise the test to avoid relying on order.
file: `mini-swe-agent/src/minisweagent/config/extra/swebench_test.yaml`
>   coverage_template: |
>     The test you wrote covers {{coverage_rate}} of the lines modified by the gold patch.
>     Now you need to update your test cases to cover these lines of code.

### 6. finding: Randomly switching between GPT-5 and Sonnet 4 at every step scored 39/50 vs 33 (Sonnet 4) and 32 (GPT-5) alone; alternating them on the full set solved 333 (66.6%). Combining models far apart in strength landed in between.
file: `swe-bench/docs/blog/posts/250820-mini-roulette.md`
> | GPT-5 + Sonnet 4 | 39 |
file: `swe-bench/docs/blog/posts/250820-mini-roulette.md`
> | Sonnet 4 | 33 |
> | GPT-5 | 32 |
file: `swe-bench/docs/blog/posts/250820-mini-roulette.md`
> * At just 50 instances, this small subsample is definitely not fully representative of the full 500.
>   The instances we randomly drew seem to be a slightly easier subset of the data (just by chance),
>   so all of the scores are slightly higher than the score on the full 500.
> * For the GPT-5 + Sonnet 4 combination, we repeated a similar experiment by alternating between the two models (rather than randomly switching) and solved 333 instances (66.6%, again outperforming both models separately).
file: `swe-bench/docs/blog/posts/250820-mini-roulette.md`
> Whenever we combined models that were further apart in performance, the combined score (and cost) was somewhere in the middle between the two models (e.g., GPT-5 with Gemini 2.5 Pro, or GPT-5 mini with GPT-5 nano).
limits: vendored SWE-bench blog post, not SWE-ABS work; 50 randomly drawn SWE-bench Verified instances, an easier-than-average subset by the authors' account; mini-swe-agent bash-only; single runs implied.

### 7. finding: Agents "succeed fast, but fail slowly": under a $3 / 250-step budget, GPT-5 models show strongly diminishing returns after 30 steps while Sonnet 4 maxes out around 100 steps, so step limits set cost.
file: `swe-bench/docs/blog/posts/250808-gpt5.md`
> For a fair comparison, all LMs benchmarked with `mini` on our [*SWE-bench (bash-only)* leaderboard](https://swebench.com) are run with a $3 budget up to 250 steps.
file: `swe-bench/docs/blog/posts/250808-gpt5.md`
> * `GPT-5-*` shows strongly diminishing returns already after 30 steps
> * Definitely don't run it for than 50 steps
> * `Sonnet 4` takes more steps and only maxes out at around 100 steps
file: `swe-bench/docs/blog/posts/250808-gpt5.md`
> Note that for this plot, we assume that if the agent doesn't `submit` its solution by step `i`, it hasn't solved the problem yet
limits: vendored SWE-bench blog post; SWE-bench Verified with mini-swe-agent; GPT-5 models at default medium verbosity/reasoning, Sonnet 4 at zero temperature; step curves assume no solve before submit; numbers read from charts.
