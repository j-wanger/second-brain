---
name: Check a suite's determinism and isolation on the reference
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the suite twice on the reference and compare results to check it is deterministic; run it once in shuffled order and compare to check its tests are isolated.

## Sources
- notes/items/testdesiderata-com.md: the note author's proposal for Beck's "deterministic" and "isolated" properties; expected to read 100% on small pure modules (inferred)
- notes/items/arxiv-org-abs-2610-33708.md: Veritas runs the suite twice, keeps only tests that pass both times with identical traces, and reruns the same test subset on clean code as each mutant's comparison point
- notes/items/gh-se2p-pynguin.md: Pynguin reruns generated tests shuffled, optionally in a fresh subprocess, and deletes any assertion failing on the unchanged module
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent ran each base suite 5 times with shuffled seeds and order and excluded any test that failed once; sound only because a full gate runs later
- notes/items/arxiv-org-abs-2103-02669.md: agent-written suites run twice on correct code, shuffled and with frozen clock and seed (proposed)

## History
- 2026-11-16 b10: created from Test Desiderata
- 2026-11-16 b28: Sources line added, from Pynguin
- 2026-11-16 b27: Sources line from Veritas
- 2026-11-16 m-b27: repaired merge damage from parallel lanes; duplicated Sources and History blocks joined into one item, every lane's lines kept; statement unchanged
- 2026-11-16 b33: Sources line added from PerfAgent
- 2026-11-17 b76: Sources line from the UI flaky tests study; statement unchanged
