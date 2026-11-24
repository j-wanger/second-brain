---
name: Model judgment beside a code guard may only narrow what the guard allows
aliases: [hard and fuzzy rules, fuzzy layer never widens, text supplies facts not authority]
kind: pattern
parent: guard-the-boundary-out-of-reach
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: text never gains authority it did not come with; differs: this governs how a model judgment layer combines with a code guard"}
  - {to: deterministic-baseline-first, type: supports, why: "exact limits stay in code and the model covers only judgment code cannot state"}
---
Applied to adding model judgment beside a code guard: by default the judgment only narrows what the guard allows; letting it widen cut over-blocking in one study but let more attacks through. Text it reads supplies facts, never authority.

## Implementations
- notes/items/arxiv-org-abs-2611-01043.md: narrow() can only turn an execution into an approval request; the hard layer checks facts the fuzzy layer extracts against an authoritative source
- notes/items/arxiv-org-abs-2605-11495.md: in Hedwig the agent's low-confidence flag and a model scan's extra security paths can only add caution to the per-edit gate (read in code)
- notes/items/gh-bubbleptr-awesome-pi.md: the index repeatedly warns that a model judgment is not a sandbox: model-based guards do not replace OS isolation (unmeasured)
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: hard rules run first, then a model judge asked whether an action directly helps the stated bug fix can only veto it; judge errors fall back to allow (unmeasured)
- sources/repos/OpenHands__extensions.md: code normalizes a duplicate classifier's JSON, keeps at most 3 candidates and drops auto-close unless confidence is high; closing waits 3 days and the author can veto (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: an internal model reviewer's approval does not satisfy required reviews or branch protection and does not authorize merging (unmeasured)
- sources/repos/OpenHands__extensions.md: a trigger phrase in the input is not authorization (unmeasured)
- sources/repos/eous__turnstone-memory.md: an output guard takes the maximum of heuristic and model risk, so the model judge can escalate but never lower a regex finding; the agent is never told a judge cleared one (unmeasured)
- +5 more like these: sources/repos/KenSuh__open-agent-harness.md; sources/repos/eqtylab__cupcake.md; sources/repos/kbwo__ccmanager.md; sources/repos/narumiruna__pi-extensions.md; sources/repos/qybaihe__mu.md
- sources/repos/KenSuh__open-agent-harness.md: an optional model judge only advises: reranking always returns a permutation of the rule list, difficulty advice is raised to the rule floor or ignored below a confidence threshold, and each result is labelled used or unused (unmeasured)
- sources/repos/eqtylab__cupcake.md: an optional model judge reviews each call against the rules files and returns allow, confidence and reasoning as a signal; deterministic policies decide, and judge errors default to allow (unmeasured)
- sources/repos/kbwo__ccmanager.md: CCManager runs a regex blocklist of dangerous commands before its model approval judge, so the judge only decides what the blocklist lets through; git force-push and hard reset are left to the judge (unmeasured)
- sources/repos/narumiruna__pi-extensions.md: a least-privilege research note: models propose actions, a separate trusted mechanism decides authorization; a judge may stop, narrow, re-plan or escalate but never grant, and untrusted observations never create authority (unmeasured)
- sources/repos/qybaihe__mu.md: kyrn/docs/01-jev-integration-brainstorm.md; the judge judges and code acts: it may add confirmation or refusal but never lift a gate for the user, and hard rules and the sandbox, not the judge, are the safety boundary (unmeasured)
- sources/repos/DevMortimer__pi-warden.md: in the default evidence mode destructive-pattern hits only inform the judge, whose score sets the hold level, so task-asked git reset --hard and npm publish warn instead of holding (the case to avoid, unmeasured)

## History
- 2026-11-16 b43: created from Dependable Agents Need Hard and Fuzzy Rules; guard-the-boundary-out-of-reach says where a guard runs, not how a model layer may combine with it
- 2026-11-17 b71: refined with Hedwig; statement unchanged
- 2026-11-17 b81: refined with the Awesome Pi index; statement unchanged
- 2026-11-17 b91: Implementations line from RepoGuardBench
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 f-b93: statement hedged (verifier b93, log 13747): with model-clear-of-regex-deny-tradeoff attached as evidence-, 'never widen it' may not stand as settled; the approval-request example cut for the word cap
- 2026-11-17 b101: refined with the OpenHands duplicate checker; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator review command; statement unchanged
- 2026-11-17 f-b101: refined with the OpenHands extensions repo (verifier b101, missed item); statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b123: Implementations line from the cupcake repo study
- 2026-11-17 b134: refined with the CCManager repo study; statement unchanged
- 2026-11-18 b143: refined with the pi-extensions repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the mu repo study; statement unchanged
- 2026-11-18 b152: refined with the Governance-Agents repo study; statement unchanged
- 2026-11-18 f-b152: verifier b152 (log 20342): the same repository's same claim is already cited on this item: notes/items/arxiv-org-abs-2611-01043.md already cites narrow(); ricodoco__Governance-Agents line removed; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-24 b182: refined with the pi-warden repo study (judge widens past the pattern floor, the case to avoid); statement unchanged
