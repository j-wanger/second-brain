---
repo: gasper60ti__flow-a11y
url: https://github.com/gasper60ti/flow-a11y
commit: b18f4085fc68566238b191fd781974918b0cc82e
studied: 2026-11-16
files_read: [README.md, benchmarking/dynamic/publication_results/v4/README.md, dynamic/analyzers/evidence_refs.py, dynamic/analyzers/fail_confidence_validator.py, dynamic/analyzers/decision_status_router.py, dynamic/analyzers/dynamic_wcag_analyzer.py, dynamic/prompts/sc_2_1_2.txt, benchmarking/dynamic/naive_browser_use_baseline.py]
---
A research artifact that runs a browser agent through a task on a real website, records a runtime trace, packs per-criterion evidence, and has an LLM judge WCAG accessibility criteria under deterministic gates and validators. It reports a 19-scenario benchmark against a naive browser-agent audit.

## Items

### 1. finding: Criterion-specific runtime evidence plus an LLM judge reached 45.6% exact five-way status accuracy versus 3.3% for a naive browser-use global audit, which detected 0 of 31 oracle failures and returned 94.5% incomplete.
file: `README.md`
> The naive browser-use global audit achieved 25 exact matches (3.3%), returned
> 723 rows as `incomplete` (94.5%), and detected none of the 31 oracle failures.
> These results support criterion-specific runtime evidence over unconstrained
> browser-agent accessibility review, but they are not sufficient for autonomous
> conformance assessment.
file: `README.md`
> | Exact five-way status accuracy (95% CI) | 349 / 765 (45.6%; 43.0-48.2%) |
> | Fail precision (95% CI) | 12 / 29 (41.4%; 17.5-64.7%) |
> | Fail recall (95% CI) | 12 / 31 (38.7%; 13.8-68.2%) |
file: `README.md`
> - The benchmark is manually curated rather than a random sample of websites.
> - Two scenarios were unscored, and only 31 scored rows are oracle failures.
limits: 19 manually curated public-web scenarios (17 scored, 765 rows), only 31 scored rows are oracle failures; live reruns not reproducible; media family's 100% reflects an all-not_applicable oracle; judge gemini-2.5-flash, browser agent gemini-3.5-flash.

### 2. finding: Adding an evidence packet, a fail-confidence validator and a calibrated status router raised fail precision from 23.5% to 41.4%, cut API calls from 609 to 203 and invalid evidence references from 35 to 0, but fail recall fell from 72.7% to 38.7% and exact accuracy from 57.5% to 45.6%.
file: `README.md`
> | Exact status accuracy | 57.5% | 45.6% |
> | Fail precision | 23.5% | 41.4% |
> | Fail recall | 72.7% | 38.7% |
> | API calls | 609 | 203 |
> | Invalid evidence references | 35 | 0 |
file: `README.md`
> Because the runs contain different completed scenarios and scored
> denominators, this comparison is historical and descriptive; it does not
> isolate the causal effect of an individual pipeline component.
limits: historical comparison with different completed scenarios and denominators (630 vs 765 scored rows); not a controlled ablation, not causal.

### 3. finding: Judge calls are input-dominated: 203 formal Gemini calls used 17,102,567 prompt tokens and 31,083 output tokens; 201 responses verified valid, 2 were invalid JSON, 0 had unresolvable evidence references.
file: `README.md`
> | Formal Gemini calls | 203 |
> | Valid verified responses | 201 |
> | Invalid JSON responses | 2 |
> | Unresolvable evidence references | 0 |
> | Prompt tokens | 17,102,567 |
> | Output tokens | 31,083 |
limits: single v4 run; none stated beyond the benchmark's scope.

### 4. technique: A deterministic applicability/evidence gate runs before the LLM; criteria with no relevant runtime feature or missing evidence get not_applicable, incomplete or warning with no model call.
file: `dynamic/analyzers/dynamic_wcag_analyzer.py`
>             if gate.gate_decision in {"warning", "incomplete", "not_applicable"}:
>                 status, decision_level = status_for_pre_llm_packet(evidence_packet)
file: `dynamic/analyzers/dynamic_wcag_analyzer.py`
>                     requires_llm=False,

### 5. technique: The judge must cite exact JSON paths into the evidence for every fail or warning; code resolves each path, maps common model aliases to real paths, and downgrades verdicts whose refs do not resolve or that contradict the pre-gate.
file: `dynamic/prompts/sc_2_1_2.txt`
> 10. Every fail or warning violation must include non-empty evidence_refs. Each evidence_refs entry must point to an exact key or nested path present in the Evidence JSON, such as focus_sequence[0].xpath, keyboard_events[1], screenshot_paths[0], status_message_mutations[0].mutation, or media_elements[0].
file: `dynamic/analyzers/evidence_refs.py`
>     """Normalize common model aliases to exact paths in the exported evidence JSON."""
file: `dynamic/analyzers/dynamic_wcag_analyzer.py`
>         if gate.gate_decision == "incomplete" and result.status != DynamicStatus.incomplete:
>             issues.append("contradicts_pre_gate_incomplete")
file: `dynamic/analyzers/dynamic_wcag_analyzer.py`
>         result = parsed if verification.valid else self._downgrade_invalid_llm_result(criterion, parsed, verification)

### 6. technique: A post-LLM fail-confidence validator re-checks every "fail" with criterion-specific rules over direct runtime sources and keeps only evidence-backed failures, recording original and validated status.
file: `dynamic/analyzers/fail_confidence_validator.py`
> class FailConfidenceValidator:
>     """Post-LLM fail validator that preserves only evidence-backed failures."""
file: `dynamic/analyzers/fail_confidence_validator.py`
>         validation = FailValidation(
>             original_status=DynamicStatus.fail.value,
>             validated_status=decision.status.value,

### 7. idea: An LLM judge should fail only on direct evidence and route weak signals to warning or incomplete, so "incomplete" is a first-class output rather than a forced guess.
file: `dynamic/prompts/sc_2_1_2.txt`
> 3. Fail only with direct evidence: use "fail" only when listed evidence directly proves this criterion applies and directly proves non-compliance.
file: `dynamic/prompts/sc_2_1_2.txt`
> 9. Downgrade weak keyword, class-name, static DOM, or script-only signals to "warning" or "incomplete"; do not convert them into "fail".
