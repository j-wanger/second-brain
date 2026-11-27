---
name: Label and investigate flaky check results
aliases: [flaky tests poison agent loops, flake-aware agent feedback]
kind: principle
parent: self-correction-needs-external-signal
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: a result that does not settle the case is labelled, not passed on as pass or fail; differs: this one is about what the acting agent is shown"}
  - {to: retry-only-on-the-cause, type: supports, why: "a pass on retry fed back to the agent teaches it that rerunning is a fix"}
---
Applied to a flaky check: label inconsistent results with their history and investigate them, since flakiness can reveal a real source bug. A later passing rerun does not prove an edit fixed it or that the failure was harmless.

## Implementations

- notes/items/gh-owainlewis-machinist.md: no flake rerun, so a flake spends a repair round (the case to avoid; inferred)
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: CI should label how far to trust each failure (likely flaky, linked to the change) (unmeasured)
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: passing when any repeat passes is a quiet retry to green; a red repeat counts as red (unmeasured)
- notes/items/heal-dev-verification-harness.md: an agent that sees a flaky test pass on retry will prefer retrying; a mandatory flake record keeps the re-run from becoming the fix (unmeasured)
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: four failure modes: phantom fix (credit an unrelated edit), false revert, a loop that may never converge, and learning that rerunning until green is acceptable (none measured)
- notes/items/arxiv-org-abs-2611-02207.md: a tester's tests must pass known-correct implementations before they may be sent to a builder as feedback, since false alarms make it break working code (the note's inference)
- notes/items/arxiv-org-abs-2610-01023.md: the note proposes that a red test enter a review brief or block a merge only if it fails on the change and passes on the base commit (inferred, untested)
- notes/items/news-ycombinator-com-item-id-50366117.md: with no re-run before repair, a flaky red check starts a fix agent and uses up a fix attempt; re-run first and do not count the re-run as a fix attempt (inferred)
- +4 more like these: notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md; notes/items/arxiv-org-abs-2103-02669.md; sources/repos/DataDog__dd-trace-js.md; sources/repos/trailofbits__necessist.md
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: a flake costs a human attention but makes an agent act wrongly, since it lacks the shrug that discounts known flakes; an agent should never see a result CI does not stand behind (opinion)
- notes/items/arxiv-org-abs-2103-02669.md: if a tester agent feeds a builder live results, a flaky test sends the builder chasing noise, so a flakiness screen should gate which tests reach it (inferred, unmeasured)
- sources/repos/DataDog__dd-trace-js.md: agent instructions require named evidence before calling a failure flaky, pre-existing or unrelated; a passing rerun alone shows nondeterminism, not that the change is unrelated (unmeasured)
- sources/repos/trailofbits__necessist.md: the triage skill lists benign explanations, nondeterminism among them, to rule out first, and says a single rerun does not prove a flaky result stable (unmeasured)

## History
- 2026-11-16 b48: created from Heal's verification-harness post (citing Osmani); no idea said how a flaky outside check misleads an acting agent
- 2026-11-16 b48: refined with the HN agentic-setup thread (claudeflow); statement unchanged
- 2026-11-16 b48: refined with Tian Pan's flaky-tests-poison-agent-loops post; statement unchanged
- 2026-11-16 b48: refined with Tian Pan's flaky-tests post (four failure modes); statement unchanged
- 2026-11-16 b52: refined with BOBA; phantom-failure-broke-passing-tests attached; statement unchanged
- 2026-11-16 b61: refined with arXiv 2610.01023; statement unchanged
- 2026-11-16 b63: refined with Datadog's Early Flake Detection docs; statement unchanged
- 2026-11-16 b64: refined with Danjou's CI-for-agents post; agent-chased-flake-four-rounds (evidence+) attached; statement unchanged
- 2026-11-16 b66: refined with Machinist; statement unchanged
- 2026-11-17 b76: refined with the UI flaky tests study; statement unchanged
- 2026-11-17 b91: Implementations line from dd-trace-js
- 2026-11-18 b160: Implementations line from the trailofbits necessist repo study; statement unchanged
- 2026-11-18 c: check-new-tests-for-flakiness demoted to technique check-new-tests-for-flakiness, attached here (owner accepted in chat 2026-11-18 (consolidation, governing-level test))
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/7 (sources/owner/2026-11-26-walkthrough-verification-7-repair-loops-and-acceptance.md); reviewer-accepted wording (review/verification-7-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
