---
name: Gate model-proposed tasks by parse, import ban, run and rerun
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Accept a model-proposed program task only if it parses, imports no nondeterministic module (checked by a syntax-tree walk), runs without error, and gives the same output when run twice; the answer comes from execution, never the model.

## Sources
- notes/items/gh-leaplabthu-absolute-zero-reasoner.md: AZR PythonExecutor.check_all and checks.py; a failing proposal earns no reward
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: AZR checks.py check_determinism compares output hashes across reruns; banned_words list in the trainer config

## History
- 2026-11-17 b70: created from Absolute Zero Reasoner
- 2026-11-17 b98: Sources line added, from the Absolute Zero Reasoner repo study
