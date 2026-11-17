---
name: Keep a test refiner from copying what the code returned
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Show the refiner only status codes and field names, never values; in code, restore any changed meaning check and block a new expected literal equal to a value seen in recent responses.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: agent/refine.py hidden mode and guard()
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: refine.py guard(); new checks may be added, but changed or dropped locked checks are restored

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
- 2026-11-17 b105: Sources line from the Requirements-as-the-Oracle repo study
