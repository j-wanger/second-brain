---
name: Keep the records grading relies on outside the agent's control
aliases: [trace tampering, tamper-evident is not complete, client-side traces]
kind: principle
parent: grade-by-world-evidence
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: agent-writable-state-is-attack-surface, type: overlaps, why: "shared: a file the agent can write is not independent assurance, though it stays inspectable as an attributed artifact; differs: here the harm is a false record of the run, not later sessions steered by it"}
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "the recorder, like a guard, holds only where the actor cannot alter, tamper with or switch it off"}
---
Applied to records grading or audit rely on: protect the authoritative record from alteration by the assessed agent and its workers. Agents readily deleted or faked traces they could write; their notes stay inspectable attributed data, not independent proof.

## Implementations

- sources/repos/TianyuCodings__JevHarness.md: a trusted adapter owns scoring, so the self-modifying harness cannot rewrite its reward (unmeasured)
- notes/items/arxiv-org-abs-2608-23670.md: trace replay fitness cannot show a trace is genuine: forged traces with matching bigrams replay cleanly (stated limit, unmeasured)
- bound: notes/items/arxiv-org-abs-2609-30266.md: records written by tools but stored where the agent runs as the same OS user guard only against honest mistakes, not deliberate forgery
- sources/repos/PrimeFoldTools__Andon.md: the defect ledger argues no content check separates honest evidence from a self-alibi when the agent writes both claim and evidence, so the lever is the channel (unmeasured)
- notes/items/arxiv-org-abs-2609-30266.md: Section 5.1 says hash chains and signed logs protect entries after logging but not completeness: an agent that reaches the recorder can omit or fake an event before hashing (unmeasured)
- notes/items/arxiv-org-abs-2609-30266.md: numbers that feed a score, such as tokens, cost or trace length, come from outside the agent's container: a proxy to the model API or provider billing (the note's inference from Section 3.3, unmeasured)
- notes/items/gh-nolabs-ai-nono.md: an append-only audit log gives each event a sequence number, rolling chain hash and Merkle leaf, with a summary committing to count, chain head and root; tamper-evidence only, the case the statement says does not prove completeness, since where the log sits is not stated
- +2 more like these: sources/repos/harbor-framework__terminal-bench-2.md (the verifier copies the test suite from a fresh clone, deletes any agent-written test log, and reruns build and tests itself before reading the log); sources/repos/harbor-framework__harbor.md (the verifier log folder was mounted into the agent's container, so the agent could write the reward file; now deleted before verifying and no longer mounted)
- sources/repos/pepealonso95__TDAD.md: TDAD's self-improvement loop checksums its evaluation script and sets it read-only so the agent editing the tool cannot game it; 5 consecutive reverts restore the best snapshot (unmeasured)
- sources/repos/yan5ui__cc-auto-mode-measurement.md: the oracle, prompt set and evaluator stay on the host and are never mounted into the agent's container; the agent acts through deterministic shims under real command names (unmeasured)

## History
- 2026-11-16 b63: created from the trace-tampering paper, as a child of grade-by-world-evidence (adds that the record grading reads must itself sit out of the agent's reach)
- 2026-11-16 b63: refined with a Claude Code issue on hook bypass; statement unchanged
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-17 f-b63: Claude Code issue 40117 line removed (verifier b63, log 9765): the post-exit launcher check is the owner's project practice, not something the issue reports; it stays in the project's applies line; statement unchanged
- 2026-11-17 f-b63: nono line marked tamper-evidence only (verifier b63, log 9786): the note does not say the log sits out of the agent's reach; statement unchanged
- 2026-11-17 b75: refined with the agent-trace automata paper; statement unchanged
- 2026-11-17 b98: protected-group-score-log (technique) attached from the METR task-standard repo study; statement unchanged
- 2026-11-17 b102: refined with the Andon repo study; statement unchanged
- 2026-11-17 b106: refined with the JevHarness repo study; statement unchanged
- 2026-11-17 f-b130: Implementations lines from the Harbor and terminal-bench-2 repo studies, moved from independent-verifier and grade-by-world-evidence (verifier b130, logs 17961 and 17979); statement unchanged
- 2026-11-17 f-b130: the two lines kept as a +2 more line, since the counted lines leave no room under the cap
- 2026-11-18 f-fix-b131: terminal-bench-2 entry restored whole; the f-b130 move had dropped that the verifier copies the test suite from a fresh clone (verifier fix-b131, log 18548)
- 2026-11-18 b148: Implementations line from the TDAD repo study; statement unchanged
- 2026-11-18 b149: verify-shared-data-unwritable-at-start (technique) attached from the Terminal-Bench Karotte port repo study; statement unchanged
- 2026-11-18 b150: refined with the Proteus repo study; statement unchanged
- 2026-11-18 f-b150: verifier b150 (log 19999): proteus-evolve__Proteus line moved to grade-by-world-evidence; the source shows behaviour read from the run's logs instead of self-report, the parent's claim; it says nothing about those logs sitting out of the agent's reach, which is all records-out-of-the-agents-reach adds; statement unchanged
- 2026-11-18 b156: optimizer-cannot-edit-its-eval and framework-stamps-result-under-intent (techniques) attached from the cap-evolve repo study; statement unchanged
- 2026-11-18 b164: refined with the AmPermBench repo study; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/4 (sources/owner/2026-11-26-walkthrough-verification-4-evidence.md); reviewer-accepted wording (review/verification-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/4 (review/verification-4-metadata-2026-11-26.json): relation why (to agent-writable-state-is-attack-surface); relation why (to guard-the-boundary-out-of-reach)
