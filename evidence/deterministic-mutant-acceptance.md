---
name: Accept a generated mutant by code checks only
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: planted-ground-truth, as: technique}
---
Accept a model-generated mutant only if its edits stay in allowed files, the patch applies and compiles, and at least one reference fail-to-pass test fails; return rejects with feedback, up to three retries.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation Judge, sec 3.1.4; retry limit 3 in the code
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation framework/mutation.py _apply_candidate
- notes/items/arxiv-org-abs-2609-36635.md: WitnessGym keeps an injected bug only if the diff is a real production change, a light syntactic check matches its type, and the replay test passes clean and fails buggy; about 63% survive, up to three attempts
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: final PDF, sec 3.1.4; retry limit 2-3
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm keeps a mutant only if every changed line is in the chosen statements, then compiles it and runs the green tests
- sources/repos/Sunny4Coding__SWE-Mutation.md: mutation.py; a reject returns its reason and the allowed files to the same agent

## History
- 2026-11-16 b25: created from SWE-Mutation
- 2026-11-16 m-b23: merged mutant-acceptance-judge into this item (same SWE-Mutation acceptance judge, created in parallel by b26 from the arXiv note of the same paper); its Sources line and attachment moved here; statement unchanged
- 2026-11-16 b27: Sources line from WitnessGym
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
- 2026-11-17 b69: attached BugFarm
- 2026-11-17 b105: Sources line from the SWE-Mutation repo study
