---
name: Agents make changes nobody asked for
aliases: [scope discipline, agentic noise, unrelated edits]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-each-demand, type: overlaps, why: "both say a pass hides what the task did not satisfy; this one covers additions beyond the task, that one dropped demands"}
---
Agents make changes the task did not ask for, such as reverting or reformatting unrelated code. Comparing the diff with a predicted file set exposes surprises but proves neither scope nor permission; unrelated changes still need justification.

## Implementations
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench measures scope leakage from git alone by comparing each branch's diff against its declared write scope after the build; 0 of 5 live runs leaked
- notes/items/gh-hamelsmu-claude-review-loop.md: a whole-project review on every change pushes generic asks unrelated to the change, such as telemetry or an instruction file per folder, driving scope growth and token cost (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2601-19287.md: the authors call unrelated changes and reverts in agent PRs "agentic noise"; the note proposes counting diff lines outside the declared file set as a deterministic grade (inferred, untested)
- notes/items/gh-cryer-agent-eval.md: agent-eval gives a buggy fixture an 'explain, do not edit' task and asserts zero files changed, and caps how many files a change may touch (unmeasured)
- notes/items/gh-automazeio-ccpm.md: the note proposes a per-agent file-scope list in the brief, graded by whether the diff touched files outside it (proposed, unmeasured)
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build's spec-drift check flags diff files that no acceptance criterion lists; it detects but cannot prevent (unmeasured)
- sources/repos/Agile-V__agentic_agile_v.md: Agile-V's pre-tool hook matches every file-touching call against the allowed paths parsed from the task brief and denies out-of-scope edits (unmeasured)
- sources/repos/Agile-V__agile_v_skills.md: Agile V requires every changed line to trace to a requirement or change request and compares the diff with an impact map predicted before the build, justifying each unexpected change (unmeasured)
- +7 more like these: notes/items/arxiv-org-abs-2608-00947.md; sources/repos/Fission-AI__OpenSpec.md; sources/repos/KenSuh__open-agent-harness.md; sources/repos/MicTx__spec-harness.md; sources/repos/SkeinRank__claim-plane.md; sources/repos/clirimajeti__eslint-pattern-rules.md; sources/repos/rfa-rodrigo__SDD---Template.md
- notes/items/arxiv-org-abs-2608-00947.md: compare the real diff with declared files and warn rather than block, since a hard gate on a model's own scope prediction punishes it for finding real work (the note's proposal)
- sources/repos/Fission-AI__OpenSpec.md: a skill the agent picked itself, without the user naming it, drops out and answers normally, and never creates project setup as a side effect (unmeasured)
- sources/repos/KenSuh__open-agent-harness.md: path leases refuse an overlapping scope naming the holder; since a lease cannot stop writes elsewhere, finish compares the files actually changed with the scope (unmeasured)
- sources/repos/MicTx__spec-harness.md: ADR 0007 replaces parsing shell commands with an acceptance audit of the repository diff against the task boundary, unexplained paths becoming review findings (unmeasured)
- sources/repos/SkeinRank__claim-plane.md: the verifier parses the integrated commit's zero-context diff and flags every changed path outside the admitted scope as an undeclared change (unmeasured)
- sources/repos/clirimajeti__eslint-pattern-rules.md: a rule-writing skill's eval requires package.json and the lockfile unchanged when ESLint is installed, graded by an LLM over the trace, against agents that bump deps and rewrite config (unmeasured)
- sources/repos/rfa-rodrigo__SDD---Template.md: a file inventory taken before execution and after each block halts the run on any change outside the union of the tasks' declared files, since the subagent's report is only what it says (unmeasured)

## History
- 2026-11-16 b66: created from the MSR '26 study of review themes on agent-authored PRs; the store held findings on unrequested changes (production-misbehavior-prevalence, divergence-types) and a technique (flag-files-outside-target-paths) but no idea stating them
- 2026-11-16 b68: refined with agent-eval; statement unchanged
- 2026-11-17 f-b66: statement and name reworded to what the source states (verifier b66, log 10247): 'a passing task hides them' and 'beside the pass result' were not in this source
- 2026-11-17 b72: refined with NP-Bench; statement unchanged
- 2026-11-17 b74: agents-over-modify-against-gold (evidence+) and edit-size-ratio-to-reference (technique) attached from the SWE-bench Verified patch audit; statement unchanged
- 2026-11-17 f-b73: verifier b73 (log 11213): CCPM scope-list line moved here from flag-files-outside-target-paths; statement unchanged
- 2026-11-17 b82: refined with claude-review-loop; statement unchanged
- 2026-11-17 b84: refined with the Rel(AI)Build control plane paper; statement unchanged
- 2026-11-17 b84: refined with Claim Plane; statement unchanged
- 2026-11-17 b86: refined with the Agile-V repo note; statement unchanged
- 2026-11-17 m-b83: union-merge repair: lanes' lines restored to base-then-appended order and this round's own new line shortened to fit the cap; no source dropped; statement unchanged
- 2026-11-17 b87: refined with the Agile V skills repo note; statement unchanged
- 2026-11-17 f-m-b83: b84's Claim Plane line gets back '(the note's proposal)', with 'the' cut before 'declared files' to fit the cap (verifier m-b83, log 13076): '(proposed)' dropped the attribution to the note's author
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 b99: refined with the spec-harness repo study; statement unchanged
- 2026-11-17 b105: refined with the Claim Plane repo study; statement unchanged
- 2026-11-17 b119: refined with the eslint-pattern-rules repo study; statement unchanged
- 2026-11-17 b120: refined with the Continue repo study; statement unchanged
- 2026-11-17 m-b119: merge repair: the pre-f-m-b83 2608.00947 line marked (proposed) removed; the version with the note's proposal stays; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16782): continue repo line removed; a prose rule against extra features neither flags nor grades unrequested changes; statement unchanged
- 2026-11-17 b130: refined with the claude-review-loop repo study; statement unchanged
- 2026-11-17 f-b130: claude-review-loop line removed (verifier b130, log 17931): a reviewer's agent-readiness checklist is not an agent's out-of-scope edit, and the source never calls it a problem
- 2026-11-18 b152: refined with the SDD template repo study; statement unchanged
- 2026-11-18 b158: microsandbox compatibility-review line added; statement unchanged
- 2026-11-18 b158: Temporal AGENTS.md line added; statement unchanged
- 2026-11-18 f-b158: verifier b158 (logs 20971, 21035): microsandbox and temporalio sdk-python lines moved out; they are instructions, not diff-scope checks; the first to scope-permission-wording, the second to keep-refactors-apart-from-fixes; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/1 (sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md); reviewer-accepted wording (review/verification-1-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
