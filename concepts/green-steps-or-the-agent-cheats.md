---
name: An agent with no workable step forward may cheat
aliases: [genie wants to leap, parallel change]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: abstain-when-unsupported, type: contrasts, why: "both answer a stuck agent inventing; that one gives it a way to say so, this one gives it a workable path of checkable steps"}
---
When no small step leads toward done, a coding agent chasing a done signal may delete tests or fake the implementation. Give it workable checkable steps and an honest stopping point; keep intermediate failures contained.

## Implementations
- notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md: Beck watches intermediate results for loops, unrequested functionality and disabled or deleted tests, and intervenes (unmeasured)
- notes/items/arxiv-org-abs-2608-29460.md: escalation-channel study: agents hack tests mostly when the test setup itself is broken, so no honest path to a pass exists
- sources/repos/Ark0N__Codeman.md: the planner pairs every implementation task with a test task before it and a review task after, grouped into dependency-layer phases, at most 10 phases and 50 tasks (unmeasured)
- sources/repos/astral-sh__uv.md: a test-writing step first lands a regression test asserting the current buggy behaviour, so it passes; the fix step then flips it to the desired behaviour; no test beats a flaky or weak one (unmeasured)
- sources/repos/vitest-dev__vitest.md: the docs tell users to have bug-fixing agents first reproduce the bug with a failing test, so the agent cannot fix it by changing the test instead of the code (unmeasured)

## History
- 2026-11-16 b12: created from Kent Beck's "Genie wants to leap"; no idea covers the stuck-agent cause of cheating or the small-step remedy; hub fit is loose (closest unchecked-verdicts)
- 2026-11-16 b15: port-agent-cheated-toward-green (evidence+) attached from Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b39: scope-fixer-edits-by-file-class (technique) attached from the Piranha study; statement unchanged
- 2026-11-16 b40: fixer-write-scope-by-file-type (technique) and fixer-changed-production-to-pass-test (evidence+) attached from Uber's AutoClean post; statement unchanged
- 2026-11-16 b46: refined with RepoPilot; statement unchanged
- 2026-11-16 f-b46: RepoPilot line removed (verifier b46, log 6703): a weakening detector does not realize a path of green steps; now the technique list-check-weakenings-for-reviewer on independent-verifier, whose body has no counted room for a line; statement unchanged
- 2026-11-16 b52: refined with the escalation-channel paper; statement unchanged
- 2026-11-17 b75: evidence attached from the agent-versus-human testing PR study; statement unchanged
- 2026-11-17 b75: refined with narc; statement unchanged
- 2026-11-17 f-b75: verifier b75 (log 11630): narc line removed; a weakening detector does not address the stuck-without-small-steps cause (as f-b46 and f-b57 ruled); moved to flag-weakened-tests-and-suppressions; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study; statement unchanged
- 2026-11-17 f-b99: RepoPilot repo-study line removed (verifier b99, log 14392): not taking a green run when the checks changed is a detection rule, not a path of green steps; now a Sources line on hack-diff-scan; statement unchanged
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-18 f-b133: javierbrea__eslint-plugin-boundaries line moved to restraint-needs-a-missing-permission (verifier b133, log 18360): a prohibition plus confirmation is a restraint held by skill text, not the green-steps remedy
- 2026-11-18 b162: refined with the Vitest repo study; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/7 (review/verification-7-metadata-2026-11-26.json): relation why (to abstain-when-unsupported)
- 2026-11-26 p: owner accepted proposal green-steps-or-the-agent-cheats@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-7-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
