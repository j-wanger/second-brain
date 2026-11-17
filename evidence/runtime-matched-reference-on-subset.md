---
name: A reimplemented gate evaluator matched the reference on 24 checks
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A separately written runtime matched a reference gate evaluator on 24 checks, 23 identical requests plus the manifest, by status and reason codes; its authors say this local subset does not establish integration, authentication or protected CI.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: conformance/RUNTIME_STATUS.md; one local run on 2026-09-14 against an unreleased preview branch; the suite's one skip is the only live-agent prompt-injection case

## History
- 2026-11-17 b87: created from the Agile V skills repo note
