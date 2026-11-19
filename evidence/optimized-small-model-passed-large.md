---
name: A small model with an optimized prompt beat a larger unoptimized one
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Optimizing a small model's prompt on its own runs, with a larger model reflecting, raised its score on a multi-check poem metric from 78.1% to 90.1%; the larger model unoptimized scored 82.4%.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/getting-started/gepa-optimization.md; one tutorial run with no seeds, trials or dataset size stated; the metric is the authors' own checker

## History
- 2026-11-18 b157: created from the DSPy repo study
- 2026-11-18 f-b157: verifier b157 (log 20921): evidence+ moved from select-changes-with-the-deployed-agent to search-from-an-archive, beside few-annotations-prompt-optimization-gain; the run has no arm optimizing on another model's runs, so it shows a reflective prompt-optimization gain, not which agent's runs to confirm changes by; statement unchanged
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; a reflective-search gain with no archive comparison; it shows quality moving with the prompt while the model is fixed); attached to record-harness-version as evidence+
