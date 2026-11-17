---
name: A compiled test plan caught bugs where raw model tests caught none
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
With an 8B model, a JSON test plan compiled to pytest by code caught 12.0% of planted bugs; raw pytest generation caught 0.0%, every test failing on the correct service, for example on placeholder credentials.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: mid-project report; FastAPI only, vague wording, 63 requirements, 141 planted bugs; single runs per variant; Llama 3.1 8B 4-bit

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study; measured result of model-plans-code-compiles-tests
