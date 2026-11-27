---
name: Review checks correctness, not whether the work should exist
aliases: [premise check, wrong premise survives review]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: independent-verifier, type: bounds, why: "an independent checker may still judge only whether the work is right, not whether it is needed"}
  - {to: passing-code-still-erodes, type: supports, why: "tests and gates that pass make unneeded code look careful"}
---
Checks of code correctness can miss whether the work should exist; a wrong premise can pass review and tests. Before implementation, check the work against the request and project purpose.

## Implementations
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: one bad research line leads to thousands of bad code lines, so people review research and plans, not code; a later essay brings back code review (n=1 evidence)
- notes/items/matthiasnehlsen-substack-com-p-13671-lines-deleted.md: four AI reviewers and gates passed every PR of an agent-built tool whose premise was wrong; it was deleted when an upstream change forced a rewrite
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: a separate reviewer agent hunts for faults in the plan before any code; plan rejections are under 10% but the authors call them the most valuable reviews (unmeasured)
- notes/items/cognition-com-blog-multi-agents-working.md: the coding agent filters reviewer findings against the user's instructions and earlier decisions, which the post says stops looping, disobeying the user and out-of-scope work (unmeasured, prompts unpublished)
- notes/items/gh-humanlayer-humanlayer.md: because agents write code faster than people review it, work is split into phases that each end in a short file, so a person corrects facts and decisions before code exists (unmeasured)
- notes/items/anthropic-com-engineering-redesigning-source-control.md: humans review every agent change for intent, not every line (unmeasured)
- notes/items/peterp-me-articles-personal-software-factories-are-a-waste-of-time.md: the post argues that with AI the frustration moves to miscommunication and building the wrong thing, which an agent pipeline does not fix (opinion, no data)
- sources/repos/Fission-AI__OpenSpec.md: review the plan before code, intent first, hunting what is missing (unmeasured)
- +3 more like these: sources/repos/MrZoyo__deslop-GPT.md; sources/repos/nirecom__agents.md; sources/repos/uber__submitqueue.md
- sources/repos/MrZoyo__deslop-GPT.md: deslop names mutual-support slop, a fallback that exists only because a test exercises it and a test that exists only because the fallback was added; neither is independent evidence (unmeasured)
- sources/repos/nirecom__agents.md: an outline step proposes 2-3 mutually exclusive directions, file paths and step sequences forbidden, before any detailed plan (unmeasured)
- sources/repos/uber__submitqueue.md: the lens prompt counts added surface the stated intent does not need (a package, interface, dependency) as a should-fix whose fix is deletion (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: ce-plan proceeds without the person's confirmation only for Lightweight plans with no call-outs; Standard and Deep plans always ask, since a short summary over many silent decisions invites rubber-stamping (unmeasured)

## History
- 2026-11-16 b12: created from the 13,671-lines-deleted post; no idea says review misses need (independent-verifier covers who checks, not what)
- 2026-11-16 f-b12: statement scoped to model reviewers and gates (verifier b12: the source shows only AI reviewers and gates missing the premise and calls questioning it the human's job, so 'human or model' was unsupported); plan-time premise check kept
- 2026-11-16 b44: plan-sanity-gate-polished-false-premises and plan-time-design-review-fewer-rounds (evidence+) attached from Claude Code issue 78346; statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b52: refined with Cognition's multi-agents-working post; statement unchanged
- 2026-11-16 b57: refined with HumanLayer RPI; statement unchanged
- 2026-11-16 b60: refined with the HumanLayer context-engineering essays; design-sketch-then-slices attached; statement unchanged
- 2026-11-16 b64: unrejected-what-if-grew-failing-patch (evidence+) attached from Qiu and Gill's Adversarial Review paper; statement unchanged
- 2026-11-16 b64: refined with Anthropic's source-control post; over-defensive-review-added-complexity (evidence+) attached; statement unchanged
- 2026-11-17 b83: refined with the personal-software-factories post; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 b99: refined with the deslop repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the advanced-context-engineering repo study
- 2026-11-18 f-b131: humanlayer__advanced-context-engineering-for-coding-agents line removed (verifier b131, log 18146): the same leverage claim from the same repository is now on the idea twice
- 2026-11-18 b144: refined with the nirecom/agents repo; statement unchanged
- 2026-11-18 b161: refined with the SubmitQueue repo note; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-24 b182: refined with the compound-engineering repo study (plan confirmation by plan depth); statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/1 (review/verification-1-metadata-2026-11-26.json): relation why (to independent-verifier)
- 2026-11-26 p: owner accepted proposal review-checks-correctness-not-need@verification-walkthrough-2026-11-26; statement replaced
