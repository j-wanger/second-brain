---
repo: ccsnow127__TeSearch
url: https://github.com/ccsnow127/TeSearch
commit: 057e28a98ba54fcd5daaf75954485b15526d05cb
studied: 2026-11-16
files_read: [README.md, configs/default.yaml, prompts/seed_system.txt, prompts/breed_compress_system.txt, prompts/breed_extend_system.txt, prompts/module_header_marked.txt, prompts/size_ask.txt, src/tesearch/kernel.py, src/tesearch/prompts.py, src/tesearch/parents.py, src/tesearch/ucb.py, src/tesearch/archive.py, src/tesearch/search.py, src/tesearch/harness/measure.py, src/tesearch/harness/executor.py, example_run/django__django__django.forms.boundfield/result.json]
---
A quality-diversity evolutionary search that uses an LLM to generate unit-test suites for a Python module that are both strong (coverage, mutation score) and small, intended as the executable improvement signal a self-evolving agent uses to judge its own rewrites.

## Items

### 1. idea: A self-evolving agent's verifier must be strong enough to catch behaviour changes and small enough to run on every proposed rewrite; optimise test suites for both.
file: `README.md`
> The delivered suite is the artifact: it runs on
> every proposed rewrite of the module, so it has to be strong enough to catch a
> behavior change and small enough to be worth running every time.

### 2. technique: Correct LLM size-instruction drift: model realized output size as requested size times a learned per-module log bias, update the bias by LMS (eta 0.2) after each call, and request a pre-compensated size clamped within 2.5x of target.
file: `src/tesearch/kernel.py`
> Asking for a suite of exactly n tests does not reliably produce n tests, and the
> error scales with the request rather than being a fixed number of tests. The
> realized size is therefore modelled in log space as
>
>     ln(realized) = ln(requested) + delta + noise,   noise ~ N(0, sigma**2)
file: `src/tesearch/kernel.py`
>     a = math.exp(math.log(tau) - delta)
>     a = min(max(a, tau / kappa_a), tau * kappa_a)
>     return max(1, round(a))
file: `configs/default.yaml`
>   eta: 0.2           # LMS step for the per-module size bias
file: `configs/default.yaml`
>   kappa_a: 2.5       # a request stays within this factor of the niche centre

### 3. technique: Feed verifier residue back inline: uncovered lines and surviving mutants are appended as comments on the exact source lines in the prompt, and failing tests are marked at their def line with the exception.
file: `src/tesearch/prompts.py`
> What the best example still misses is marked inline, at the end of the line it
> refers to, because a mark sitting next to the code is far easier to act on than a
> list of line numbers somewhere else:
>     # <-- NOT COVERED YET          module line none of the passing tests execute
>     # <-- SURVIVING MUTANT: <op>   module line where that mutation survives
>     # <-- FAILING: <exception>     def header of a test that fails

### 4. instance: The prompt never truncates the module or example suites, on the stated grounds that clipping hides the lines the call must cover (unmeasured).
file: `src/tesearch/prompts.py`
> Nothing is ever truncated: a clipped module hides the very lines the call
> is asked to cover, and a clipped example cuts a test in half.

### 5. technique: Few-shot parents are two prior candidates nearest the target size, ordered weakest first so the strongest sits last, each labelled with measured metrics and a numeric comparison note so the note never overclaims.
file: `src/tesearch/parents.py`
>     """Weakest first, so the strongest example sits last in the prompt.
file: `src/tesearch/parents.py`
>     Both changes are stated with their measured numbers, so the note is never a
>     claim the numbers do not support. A version that is no worse in quality and
>     smaller is called out as the stronger kind of improvement.

### 6. technique: Score generated tests only on their passing subset, since a failing test would "kill" every mutant; re-probe coverage on that subset and drop the suite if it is flaky on rerun.
file: `src/tesearch/harness/measure.py`
> A failing test trivially "kills" every mutant, so mutation is scored on the green
> subset only, and coverage is re-probed on it because a failing test executes part
> of the module before it raises.
file: `src/tesearch/harness/measure.py`
>     if not mut.get("green", True):
>         return None                     # flaky: the green subset did not pass again

### 7. technique: Guard against overfitting the search signal: 60 mutants score the search, and a disjoint held-out set of 800 scores only the delivered output once.
file: `configs/default.yaml`
>   search_mutants: 60 # mutants the search is scored against
>   eval_mutants: 800  # held-out mutants, used only on the delivered suite
file: `src/tesearch/search.py`
>         model wrote fewest tests for. Its passing subset is what ships, and it is
>         scored once against the held-out mutants it was never optimised on."""

### 8. technique: A bandit chooses which output size to request next, with a size penalty switched on only once best quality passes a gate (H 0.85), so the search favours compact outputs after quality is reached.
file: `src/tesearch/ucb.py`
>     def lam(self) -> float:
>         """Strength of the size penalty: zero until quality passes the gate."""
>         return max(0.0, self.hv_best - self.H)
file: `configs/default.yaml`
>   H: 0.85            # quality gate: size pressure starts once best hv exceeds it

### 9. technique: A harness failure costs one LLM call rather than the run; three consecutive measurement failures abort it.
file: `src/tesearch/search.py`
>         except Exception as exc:  # noqa: BLE001 — a harness hiccup costs one call, not the run
file: `src/tesearch/search.py`
>             if self._harness_errors >= 3:

### 10. finding: Example run with gpt-5.4 at 50 calls per module delivered 7 tests (held-out hv 0.972, largest tried 102) for pytest evaluate.py and 21 tests (held-out hv 1.000, largest tried 124) for django boundfield.py.
file: `README.md`
> | `_pytest/mark/evaluate.py` | 7 | 1.000 | 1.000 | 102 | 0.972 |
> | `django/forms/boundfield.py` | 21 | 1.000 | 1.000 | 124 | 1.000 |
file: `README.md`
> Each module takes 40–70 minutes for the default 50 LLM calls; `--jobs 2` runs both at
file: `example_run/django__django__django.forms.boundfield/result.json`
>   "model": "gpt-5.4",
limits: two modules from TestGenEval-lite, a single run each, one model (gpt-5.4); no baseline comparison in the repo.
