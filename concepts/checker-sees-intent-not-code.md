---
name: A checker that reads the code inherits its bugs
aliases: [blind oracle, implementation-hidden tester, regression oracle]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: supports, why: "a checker built from the code passes the code; a panel with wrong candidates exposes it"}
---
A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give it intent and interface; warning that code may be buggy does not help.

## Implementations
- notes/items/arxiv-org-abs-2410-21136.md: classifies LLM-written assertions on correct and mutated Java code, with method only, docstring added, or the whole class shown
- notes/items/arxiv-org-abs-2412-14137.md: test generators that drop or repair failing tests and infer intent from code kept tests that lock bugs in; the authors recommend generating from requirements
- notes/items/gh-championswimmer-pi-subagent-manager.md: fresh agents with a self-contained task, without the thread's conclusions, for adversarial review (unmeasured)
- notes/items/gh-webpro-nl-knip.md: a production-mode reachability run finds code reached only by tests, proposed as a check that a test writer stayed on the public interface (inferred, not run)
- notes/items/arxiv-org-abs-2606-26294.md: a reviewer wrote its acceptance checklist from the task statement alone before seeing the patch, yet still accepted nearly every patch; one search run
- notes/items/arxiv-org-abs-2402-09171.md: TestGen-LLM discards generated tests failing on current code, lacking an oracle to tell a bug from a wrong assertion (unmeasured)
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval keeps only generated tests passing alone on the real code, which also rewards many weak tests and misses order-dependent ones (the case to avoid)
- notes/items/arxiv-org-abs-2501-12862.md: ACH uses the current code as oracle, so by its authors' account it cannot find existing bugs (unmeasured)
- +4 more like these: notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md (unmeasured); notes/items/gh-se2p-pynguin.md (mutant diffs reveal the code; inferred); notes/items/docs-openclaw-ai-help-testing-writing-tests.md (expected values not from the subject); notes/items/gh-mrzoyo-deslop-gpt.md (outside root, unmeasured)
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: a check that repairs itself hides signal: an agent rerunning tests accepts whatever the generator wrote, bugs included; keep the generated diff visible (inferred, unmeasured)
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: acceptance criteria are written before code in the team's harness (unmeasured)
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills: a separate tester session sees only the instruction, observable inputs, background docs and output files, never the skill code, the maker's reasoning or the hidden tests
- notes/items/arxiv-org-abs-2610-14161.md: Gungnir keeps the analyst that writes goals apart from the coder that meets them, and lets no model write oracles (unmeasured design)
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: do not make mutation score the agent's target when the code may be buggy: survivors against a wrong implementation can push it to lock in the bug (cites an earlier study; not measured here)
- notes/items/arxiv-org-abs-2308-16557.md: MuTAP repairs a failing assertion by copying the output the code under test returns, so its tests snapshot current code and would pass a bug (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2404-10304.md: TrickCatcher rejects majority voting because variants generated after seeing the program under test inherit its bug (unmeasured)
- notes/items/arxiv-org-abs-2610-34487.md: a property-test writer that saw a failure narrowed its generator until the failure left the final test; in the torch.fft.ifftshift case only the report kept it (the case to avoid)
- bound: notes/items/arxiv-org-abs-2610-34487.md: low observability: a documented property the program's output does not reveal cannot be tested from intent alone
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: the post names the current-code oracle as ACH's central open problem: its hardening tests guard future regressions but cannot catch faults already present, which needs a real oracle
- notes/items/gh-dubzzz-fast-check.md: fast-check's test-writing skill warns against a property that reimplements the module's algorithm; such a property is not test design (unmeasured)
- notes/items/gh-githubnext-testpilot.md: coverage of tests that pass against the real implementation, as a success measure, rewards tests that bless current behaviour, bugs included (unmeasured)
- notes/items/gh-testing-library-dom-testing-library.md: tests that reach into internals break on every refactor and still miss real bugs, so queries touch only what a user can perceive (unmeasured)
- notes/items/neurips-cc-virtual-2026-171477.md: spec-driven property testing: properties derived from the implementation inherit its choices and test what the code does, not what it should do (abstract only)
- notes/items/playwright-dev-docs-test-agents.md: Playwright's healer may change assertions and expected values to make a failing test pass, so tests agree with what the code does now (the case to avoid, unmeasured)
- notes/items/playwright-dev-docs-test-agents.md: Playwright's generator journals each executed browser action with its exact code and writes assertions from what it saw the live app do, so the implementation is the oracle (the case to avoid, unmeasured)
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: PROBE's adversary edits the real source; where the tester must not see code, a white-box adversary would leak the implementation into its context, so the adversary works from intent and interface (inferred, unmeasured)
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover keeps only generated tests that pass on the current code, so a test that would expose a bug fails and is discarded (the case to avoid)
- notes/items/arxiv-org-abs-2606-18168.md: cites a study finding that model-written oracles encode the code's actual behaviour rather than the expected one (cited, not measured here)
- notes/items/gh-yamadashy-repomix.md: a leak route: Repomix's signature compression keeps every comment, including those in bodies, and private helper signatures, so it is not an interface-only view (read in code, not run)
- notes/items/gh-zju-aces-ise-chatunitest.md: ChatUniTest sees the focal method's source and deletes generated tests that fail on the current code, so its tests confirm existing behaviour (the case to avoid)
- notes/items/kentcdodds-com-blog-testing-implementation-details.md: a separate tester agent should test the builder's work only through its public interface, or it gives false-negative feedback on every refactor (the note's inference, unmeasured)
- notes/items/arxiv-org-abs-2603-11078.md: reviewer recall dropped where the needed knowledge lived outside the diff (usability, functional suitability), which argues for giving reviewers intent and interface, not just the diff (no numbers in the note)
- notes/items/gh-microsoft-playwright.md: Playwright's test-healer prompt tells the agent to fix assertions and expected values until the test passes, or mark it fixme: a tester that weakens tests to go green (the case to avoid)
- notes/items/arxiv-org-abs-2402-09745.md: a wait oracle that asserts the final values seen in one recording run of the current implementation can encode current behaviour as expected (unmeasured)
- notes/items/gh-microsoft-playwright-cli.md: a plan, generate, heal loop edits failing tests until they match observed behaviour, and codegen from recorded actions records what the code does, not the intent (the case to avoid, unmeasured)

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper as a child of independent-verifier; adds independence of information, not only of agent
- 2026-11-16 b10: refined with the test-generator design-choices preprint; statement widened from reading the code to any shaping by it (filter or repair against it), shown in that source
- 2026-11-16 b14: refined with pi-subagent-manager; statement unchanged
- 2026-11-16 b14: docstring-stub-for-test-designer (technique) attached from Commit0; statement unchanged
- 2026-11-16 b14: behavior-contract-before-test (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-16 b15: refined with knip; statement unchanged
- 2026-11-16 b17: refined with the Red Queen Gödel Machine; statement unchanged
- 2026-11-16 b24: no-snapshots-from-test-designer (technique) attached from Vitest; statement unchanged
- 2026-11-16 b25: refined with TestGen-LLM; statement unchanged
- 2026-11-16 b25: refined with TestGenEval; statement unchanged
- 2026-11-16 b25: refined with ACH; two earlier glosses shortened for room; statement unchanged
- 2026-11-16 b27: assertion-from-spec-only (technique), spec-guided-oracle-gain-capped and code-shown-lowered-detection (evidence+) attached from the traditional test criteria study; statement unchanged
- 2026-11-16 b27: prompt-only-witness-reviewer (technique) attached from TestJack; statement unchanged
- 2026-11-16 b27: spec-first-then-mutants-verifier (technique) and spec-phase-found-most-faults (evidence+) attached from the independent verifier study; statement unchanged
- 2026-11-16 b27: refined with the Trail of Bits mutation testing post (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 f-b27: code-shown-lowered-detection detached and marked dropped (verifier b27, log 3420): duplicate of spec-guided-oracle-gain-capped without its confound; statement unchanged
- 2026-11-16 f-b28: Pynguin counted line added, moved from docstring-stub-for-test-designer (verifier b28, log 3662): mutant diffs reveal the code to a code-blind tester; statement unchanged
- 2026-11-16 f-b28: pi-subagent-manager line shortened for room (dropped the forks-for-continuation clause, not about the checker); statement unchanged
- 2026-11-16 b35: refined with OpenClaw's test-writing guide (counted line); statement unchanged
- 2026-11-16 b37: refined with deslop (counted line); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: refined with matklad's self-modifying code post; rewrite-expectations-only-on-flag (technique) attached; statement unchanged
- 2026-11-16 b43: evidence attached from the dynamic-concurrency study; statement unchanged
- 2026-11-16 b44: refined with the each::labs agent-timing post; statement unchanged
- 2026-11-16 b51: refined with CoEvoSkills; intent-tester-raised-skill-pass (evidence+) and intent-tester-missed-exact-contract (evidence-) attached; statement unchanged
- 2026-11-16 b51: claim-only-adversaries and candidate-state-on-disk-kept-from-adversaries (technique) attached from Refute-or-Promote; statement unchanged
- 2026-11-16 b51: spec-raised-monitor-recall (evidence+) attached from Failure as a Process; statement unchanged
- 2026-11-16 b52: evidence attached from TDD-Agent; statement unchanged
- 2026-11-16 b52: refined with Gungnir; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- 2026-11-16 b54: refined with Test Double's mutation-testing post; statement unchanged
- 2026-11-16 b54: function-body-raised-test-pass-rate (evidence-) attached from TestPilot; it limits only the cost side (pass rate), not the statement's claim, so no rewording proposed; statement unchanged
- 2026-11-16 b54: refined with MuTAP; statement unchanged
- 2026-11-16 b55: refined, Implementations line from TrickCatcher
- 2026-11-16 b56: refined and bounded with the property-test writers study; properties-mostly-from-docs attached; statement unchanged
- 2026-11-16 b56: refined with Meta's mutation-testing post; statement unchanged
- 2026-11-16 b57: refined with fast-check; statement unchanged
- 2026-11-16 b57: refined with the TestPilot repo study; statement unchanged
- 2026-11-16 b57: refined with requirements-as-the-oracle; statement unchanged
- 2026-11-16 b57: refined with DOM Testing Library; statement unchanged
- 2026-11-16 b57: refined with Spec-Driven PBT; statement unchanged
- 2026-11-16 b58: refined with Playwright's test agents (two lines: the healer and the journal-built generator); statement unchanged
- 2026-11-16 b58: refined with PROBE (property-based testing); statement unchanged
- 2026-11-16 f-b51: intent-tester-raised-skill-pass detached (verifier b51, log 7663): no arm gives a tester the code; statement unchanged
- 2026-11-16 f-b57: requirements-as-the-oracle line removed (verifier b57, log 8748): the finding refiner-copied-observed-values already carries bug adaptation on this idea; statement unchanged
- 2026-11-16 b63: shadow-mount-hides-paths (technique) attached from Gondolin; statement unchanged
- 2026-11-16 b67: refined with Qodo Cover; statement unchanged
- 2026-11-17 b70: refined with All Smoke, No Alarm; statement unchanged
- 2026-11-17 b71: refined with Repomix; statement unchanged
- 2026-11-17 b73: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b73: refined with the ChatUniTest repo study; statement unchanged
- 2026-11-17 b73: refined with the testing-implementation-details post; statement unchanged
- 2026-11-17 b74: refined with CR-Bench; statement unchanged
- 2026-11-17 f-b70: 2606-18168 line removed (verifier b70, log 10836): it cited arXiv 2410.21136, already this idea's own source; statement unchanged
- 2026-11-17 b75: evidence attached from SpecGuard; statement unchanged
- 2026-11-17 b75: refined with Playwright; statement unchanged
- 2026-11-17 b78: refined with WEFix; statement unchanged
- 2026-11-17 f-b73: verifier b73 (log 11215) and b74 (log 11351): CCPM line moved to independent-verifier (shared-plan dependence, not reading the code); the diff-only review line removed, a missing-context failure no idea covers
- 2026-11-17 b81: refined with microsoft/playwright-cli; statement unchanged
