---
name: Rerun a request in a stricter output format after a parse error
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When the model's reply in the default field-marker format fails to parse, catch the parse error and re-run the same request through a JSON output format; the fallback is on by default and can be turned off.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/adapters/chat_adapter.py and docs/docs/diving-deeper/adapters.md (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
