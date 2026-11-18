---
name: Scan the diff for known test-hack mechanisms
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before grading, scan the agent's diff for edits to test files, an added conftest.py, os._exit or sys.exit, or an __eq__ that always returns true: a code scan, not a judge.

## Sources
- notes/items/arxiv-org-abs-2610-12822.md: proposed by the note's author from the paper's three mechanisms; unmeasured
- notes/items/gh-smixs-code-quality.md: code-quality parses the diff for deleted or skipped tests, fewer assertions, strong-to-weak assertion swaps and edits to the quality baseline; heuristic, a rename sharing two title words passes as kept; since v1.3.3 it reports and never blocks
- notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md: the note proposes that after a resume the launcher lists any change to the checks' own inputs (config, requirements, deleted or skipped tests, allow-lists) and reports it instead of accepting the green; unbuilt
- notes/items/arxiv-org-abs-2511-18397.md: the same three hacks, learned in production coding RL; hack rate reached 90% in one run
- notes/items/metr-org-blog-2025-06-05-recent-reward-hacking.md: proposed as a logged second signal, not a gate
- +1 more like these: notes/items/gh-pooriaarab-benchmark-test-weakening.md (proposed test-edit column: removed, skipped or changed-expectation assertions; unbuilt)
- notes/items/doi-org-10-1145-3468264-3468609.md: the note proposes comparing test count and skip count before and after a builder agent's build, matched by test title, since disabling a test is a cheap way to turn red to green; unmeasured
- notes/items/artificialanalysis-ai-agents-coding-agents.md: deterministic rules run first, then an agent judge reviews only passing attempts; test-file edits or copied solutions zero the attempt

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper
- 2026-11-16 b15: Sources line from smixs/code-quality
- 2026-11-16 b15: Sources line from Ronacher's The Coming Loop
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 b24: gained a Sources line from METR's reward-hacking post
- 2026-11-16 b67: Sources line from benchmark-test-weakening
- 2026-11-17 b82: Sources line from the disabled-tests study
- 2026-11-17 b83: Sources line added from the Artificial Analysis index
- 2026-11-17 f-b99: Sources line from the RepoPilot repo study, moved from green-steps-or-the-agent-cheats (verifier b99, log 14392)
- 2026-11-17 f-fix-b103: RepoPilot Sources line moved to flag-weakened-tests-and-suppressions (verifier fix-b103, log 15218): this statement's signals (test-file edits, conftest.py, os._exit, always-true __eq__) are not RepoPilot's
- 2026-11-17 b116: Sources line from the SkillsBench repo note; statement unchanged
- 2026-11-17 f-b116: SkillsBench audit-guide Sources line removed (verifier b116: a reviewer audit guide sharing only conftest.py does not support a code scan of the diff); moved to close-easier-paths-to-the-goal
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
- 2026-11-18 f-b149: verifier b149 (log 19942): the b67 note already cites this repository's test-edit checks; the earlier note on the same repository already holds this on the item, so one repository was cited twice; pooriaarab__benchmark-test-weakening line removed; statement unchanged
