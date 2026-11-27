---
name: Differently built checkers miss different cases
aliases: [checker ensemble, union of methods, complementary test writers]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: hybrid-retrieval, type: overlaps, why: "shared: signals that miss different items are combined rather than one tuned; differs: that one ranks retrieved memory, this one finds failures in work"}
  - {to: independent-verifier, type: supports, why: "a union of checkers can lower how often wrong work passes every check"}
  - {to: rerun-one-checker-and-merge, type: overlaps, why: "shared: combining finders that miss different cases catches more; differs: that one reruns one checker on the same input, this one combines checkers built by different methods"}
---
Checkers built by different methods, such as test writers or reviewers, can miss different cases, so a union can catch more than the best one. Add one when its measured gain justifies the cost, delay and false alarms.

## Implementations
- notes/items/arxiv-org-abs-2610-14808.md: Testuary sends one prompt 25 times, repairs each suite by code and merges them structurally before any agent loop
- bound: notes/items/gh-kyy-logs-code-review-gate-skill.md: several fresh probe agents each write their own findings, but all share one model and no comparison with a single reviewer exists, at about four times the cost (unmeasured)
- bound: sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: ARIS argues two model families capture most of the gain and more reviewers add cost and coordination with diminishing returns (unmeasured)
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench compares zero-shot, LIBRO and agent test writers on reproducing reported bugs; the top four methods' solved sets only partly overlap
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: union runtime-coverage edges with static import-graph edges for test selection, catching tests that build paths in pieces or spawn processes (the note's proposal, unmeasured)
- notes/items/gh-uber-piranha.md: one agent reviewer per property (no additions, preserves semantics, no intent drift, no leftovers); any failed property drops the diff; claimed to beat one end-to-end reviewer (unmeasured)
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: two reviewers from different model families each review every PR (unmeasured)
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD fans review out to up to four context-free lenses (diff only, edge cases, verification gaps, intent), all on the same model (unmeasured)
- +13 more like these: notes/items/gh-kyy-logs-code-review-gate-skill.md; notes/items/gh-cloudflare-security-audit-skill.md; notes/items/anthropic-com-research-multiagent-systems.md; notes/items/arxiv-org-abs-2601-04171.md; notes/items/openhands-dev-blog-20260506-the-verification-stack.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/QoderAI__better-harness.md; sources/repos/SongT-50__ccr.md; sources/repos/abhinavagarwal07__refute-or-promote.md; sources/repos/antithesishq__bombadil.md; sources/repos/fallow-rs__fallow.md; sources/repos/hamelsmu__claude-review-loop.md; sources/repos/kirodotdev__KiroCrew.md
- notes/items/gh-kyy-logs-code-review-gate-skill.md: several fresh probe agents each write their own findings, but all share one model and no comparison with a single reviewer exists, at about four times the cost (unmeasured)
- notes/items/gh-cloudflare-security-audit-skill.md: Cloudflare's security-audit README says one run found about half of what repeated runs found in total; no data in the repo (unmeasured)
- notes/items/anthropic-com-research-multiagent-systems.md: the note infers that a reviewer sharing the builder's model and context shares its blind spots, so use a different view or model (inferred from conformity results, unmeasured)
- notes/items/arxiv-org-abs-2601-04171.md: Agentic Rubrics: rubric scoring plus agent-written tests selected better than either alone (no numbers in the note)
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: stacked checks (a trained critic before push, a review agent, a QA agent, an iterate loop) let the agent fail early so humans see only changes worth merging (vendor claim)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: after review findings are verified, one more fresh finder given the verified list looks only for defects not on it, at most 8, and returns nothing rather than padding (unmeasured)
- sources/repos/QoderAI__better-harness.md: spec review runs at least two different agent CLIs on the same read-only prompt, the lead merges, and acceptance needs no P1 or P2 finding rather than an average score (unmeasured)
- sources/repos/SongT-50__ccr.md: N reviewers run as separate calls with rotating perspective prompts (security, logic, design) on one model, and a director merges them; consensus comes from the director's own attribution, not a code match (unmeasured)
- sources/repos/abhinavagarwal07__refute-or-promote.md: a surviving candidate gets a final critique from another vendor's model, given a minimal prompt, and all its objections must be addressed before acceptance (unmeasured)
- sources/repos/antithesishq__bombadil.md: property-based UI exploration is pitched as covering what example tests written by people or coding agents never thought to test (unmeasured)
- sources/repos/fallow-rs__fallow.md: review agents get disjoint scopes, and approval votes do not outweigh a demonstrated defect (unmeasured)
- sources/repos/hamelsmu__claude-review-loop.md: a different model fans out up to 4 parallel review sub-agents chosen by project type, then one consolidator deduplicates their findings into one severity-ordered file (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: debate panels moved to one model by default since the slowest model sets each round's pace, keeping a cross-family one-shot review of the final file for shared blind spots (unmeasured)

## History
- 2026-11-16 b25: created from SWT-Bench; no idea covered combining complementary checkers (review-tools-union-beats-best had been parked on independent-verifier); test-writers-union-beats-best and review-tools-union-beats-best (evidence+) attached
- 2026-11-16 b25: three-model-union-solved-more (evidence+) attached from TDD-Bench Verified; statement unchanged
- 2026-11-16 f-b26: union-of-cells-covers-more-bugs (evidence+) attached from PBT-Bench, moved from search-from-an-archive (verifier b26, log 3341); statement unchanged
- 2026-11-16 b35: refined with the Datadog Test Impact Analysis docs; statement unchanged
- 2026-11-16 b37: bounded with code-review-gate-skill; statement unchanged
- 2026-11-16 b39: refined with the Piranha study; statement unchanged
- 2026-11-16 b39: refined with the KiroCrew post; statement unchanged
- 2026-11-16 b39: merged-finder-passes-doubled-noise (evidence+ and evidence-) and verifier-vote-lost-real-bugs (evidence+) attached from the Kodus recall post; statement unchanged
- 2026-11-16 f-b37: kyy-logs line's bound: prefix removed (verifier b37, log 5040): the source measured nothing and shows no failure, only that no comparison exists; kept as an unmeasured line; strongest-verdict-wins (technique) attached here from Cupcake (f-b36, verifier b36 log 4934); statement unchanged
- 2026-11-16 b45: Implementations line from BMAD-METHOD
- 2026-11-16 b45: Implementations line from Cloudflare's security-audit skill
- 2026-11-16 b49: Implementations line from Anthropic's multi-agent systems survey; statement unchanged
- 2026-11-16 b50: refined with Agentic Rubrics; rubric-flags-real-problems-tests-pass attached; statement unchanged
- 2026-11-16 f-b45: security-audit-skill line removed (verifier b45, log 6508): repeated runs of one skill are one method, not checkers built by different methods; statement unchanged
- 2026-11-16 b51: stratified-context-hunters (technique) and cross-family-critic-caught-approved-fixes (evidence+) attached from Refute-or-Promote; statement unchanged
- 2026-11-16 b52: escalation-reports-added-detection attached; statement unchanged
- 2026-11-16 b54: many-same-lineage-reviewers-missed (evidence+) attached from Surge AI's harness benchmark; statement unchanged
- 2026-11-16 f-b48: refined with OpenHands' verification-stack post (moved from the dropped pair-guides-with-sensors; verifier b48, log 7139); statement unchanged
- 2026-11-16 b56: refined with Testuary; union-of-sampled-suites attached; statement unchanged
- 2026-11-17 b79: two-analyzers-overlapped-little (evidence+) attached from the design-issues study of AI IDE-built projects; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b105: refined with the ccr repo study; statement unchanged
- 2026-11-17 b110: refined with the refute-or-promote repo; statement unchanged
- 2026-11-17 b114: Implementations line from the bombadil repo; statement unchanged
- 2026-11-17 b115: rotated-order-audit-runs-merged (technique) attached from the divan repo study; statement unchanged
- 2026-11-17 b119: overlaps relation to rerun-one-checker-and-merge; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b130: refined with the claude-review-loop repo study; statement unchanged
- 2026-11-17 b133: complementary-reviewers-union (evidence+) attached from the code-review-benchmarks repo study; statement unchanged
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 b163: refined with a second ARIS repo study; statement unchanged
- 2026-11-18 c: repaired-variants-as-differential-oracle demoted to technique repaired-variants-as-differential-oracle, attached here ('have the model write repaired variants of it and use them as a differential oracle' is one specific, single-study way to add a differently built checker to a passing suite, which union-of-checkers-catches-more covers ('Run several built differently and combine').)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/2 (review/verification-2-metadata-2026-11-26.json): relation why (to independent-verifier)
- 2026-11-26 p: owner accepted proposal union-of-checkers-catches-more@verification-walkthrough-2026-11-26; statement replaced
