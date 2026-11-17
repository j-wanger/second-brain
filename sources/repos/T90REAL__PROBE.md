---
repo: T90REAL__PROBE
url: https://github.com/T90REAL/PROBE
commit: d4cb7595fa8c31b379667c6dfcddf3740c233c49
studied: 2026-11-16
files_read: [README.md, bugs.txt, probe.example.toml, benchamrk/README.md, benchamrk/old_experiment_data/README.md, probe/old_scripts/prompts.py, probe/old_scripts/validator.py, probe/old_scripts/runner.py, probe/old_scripts/generator.py, probe/agent/headless.py]
---
An LLM pipeline that generates property-based tests (pytest + Hypothesis) for Python functions, hardening them through a generator/validator loop in which an adversary model writes wrong implementations that the suite must reject.

## Items

### 1. technique: Adversarial refinement: LLM writes up to 3 plausible-but-wrong counter-implementations, each is executed against the test suite; any survivor drives a new strengthened property, for up to max_refinement_rounds (default 3).
file: `probe/old_scripts/runner.py`
> ctr_impls = self.validator.generate_counter_implementations(task, combo_code, max_candidates=3)
>                     for ctr_impl in ctr_impls:
>                         ctr_exec = self._execute_counter_implementation(task, combo_code, ctr_impl)
file: `probe/old_scripts/runner.py`
> if survivor is None or rounds >= self.max_refinement_rounds:
>                     continue
>                 ctr_impl, ctr_exec = survivor
>                 next_prop = self.planner.strengthen_property(target=target, constraints=cons, context_functions=task_ctx, semantic_edges=task_edges, existing_properties=valid_props, counter_implementation=ctr_impl, counter_execution=ctr_exec)
file: `probe/old_scripts/prompts.py`
> If the execution feedback says the counter-implementation really passed the suite, treat that as hard evidence
> that the current suite failed to distinguish behaviors. Strengthen against that observed escape, not just the
> natural-language description of the counter-implementation.

### 2. technique: An LLM triage step classifies each failing generated test as code_defect (repair the test), property_defect (replan the property, with loop detection) or library_defect (report a bug); unparseable triage output defaults to code_defect.
file: `probe/old_scripts/prompts.py`
> Given a failing execution and the testing task, classify the failure into exactly one:
> - code_defect
> - property_defect
> - library_defect
file: `probe/old_scripts/validator.py`
> return ValidationDecision(error_type='code_defect', reasoning='Validator returned a non-JSON diagnosis; continue repairing the generated test harness from the execution error.', fix_suggestion=snippet)
file: `probe/old_scripts/runner.py`
> return PropertyAttempt(property_text=task.property_candidate.property_text, status='property_error', evidence=task.property_candidate.evidence, evidence_type=task.property_candidate.evidence_type, confidence=task.property_candidate.confidence, mode_label=task.property_candidate.mode_label, oracle_hint=task.property_candidate.oracle_hint, code=code, error_message=last_err, reasoning=f'{decision.reasoning} Replan loop detected.')

### 3. technique: Passing-but-weak LLM tests are caught by static heuristics (pytest.skip, st.functions, 3 or more assume() calls, broad try/except) and sent back for repair with the reasons, instead of being accepted because they pass.
file: `probe/old_scripts/generator.py`
> if "pytest.skip(" in norm:
>             issues.append("The test uses pytest.skip, which can make the property vacuous.")
file: `probe/old_scripts/generator.py`
> if norm.count("assume(") >= 3:
>             issues.append("The test relies on too many assume() calls and may be vacuous.")
file: `probe/old_scripts/runner.py`
> stronger = self.generator.repair_code(task, code, 'The test passes but is too weak for mutation strength: ' + ' '.join(strength), combined_pbt_code=combined)

### 4. technique: Code put into a prompt is cut to 12000 chars by keeping the first two thirds and last third with a truncation marker, and the prompt tells the model the code may be truncated.
file: `probe/old_scripts/validator.py`
> def _compact_code_for_prompt(self, code: str, max_chars: int = 12000):
>         norm = code.strip()
>         if len(norm) <= max_chars: return norm
>         # remove blank
>         head = max_chars * 2 // 3
>         tail = max_chars - head
file: `probe/old_scripts/prompts.py`
> The provided combined_pbt_code may be truncated around the middle to fit the prompt budget; focus on the visible assertions and properties.

### 5. finding: PROBE-generated tests reach 80.15% overall mutation score vs 71.61% for a baseline (82.80% vs 72.14% on the passing intersection); largest gap on simplejson, 52.00% vs 23.00%.
file: `benchamrk/old_experiment_data/README.md`
> | Overall | 80.15% | 71.61% |
> | Passing intersection | 82.80% | 72.14% |
file: `benchamrk/old_experiment_data/README.md`
> | simplejson | 52.00% | 23.00% |
file: `benchamrk/old_experiment_data/README.md`
> > Important: these files are not the original experimental data used in the paper. They were produced after updating parts of the implementation and rerunning the full experiment. The tested dataset is the same.
limits: not the paper's original data, rerun after implementation changes; mutants from mutmut 3.4.0; baseline not described in the repo; model, trials and seeds not stated here.

### 6. instance: Every LLM-proposed property must cite evidence (docstring, code, cross-function contract or a named mathematical convention) and the model may return none rather than invent one. (unmeasured)
file: `probe/old_scripts/prompts.py`
> 3. Every property must be justified by explicit evidence from:
file: `probe/old_scripts/prompts.py`
> If no more justified properties exist, return {"properties": []}.
