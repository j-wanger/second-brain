---
name: Test generation can benefit from a pipeline
aliases: [LLM test generation pipeline, wrong oracles, test repair loop]
kind: pattern
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: supports, why: "a generated test can run cleanly yet assert a wrong expected value, so its quality has to be measured, not assumed from it passing"}
  - {to: union-of-checkers-catches-more, type: overlaps, why: "shared: the expected value is the weak point of model-generated tests; differs: that one takes the oracle from repaired variants that disagree with the program"}
---
In one study, model test generation worked better as a pipeline (intent summary, repair, survivor feedback) than one prompt; the authors rank the summary first and survivor feedback last. Most unrepairable generated tests had wrong oracles.

## Implementations
- notes/items/arxiv-org-abs-2506-02954.md: MutGen summarizes the method's intent, repairs compile and assertion failures with separate prompts, and lists surviving mutants in the prompt for four rounds
- sources/repos/Gen-Verse__CURE.md: CURE's test prompt has the model design an input it can reliably handle, derive the output step by step, and redesign the input when unsure of the output (unmeasured)
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: ChatTester first asks the model for the focal method's intention, puts it in the generation prompt, then repairs the test in rounds; its stop after 3 non-improving refinements may never fire (unmeasured)

## History
- 2026-11-16 f-fix-b51: created (verifier fix-b51, logs 8305, 8307): the f-b50 store_gap said no idea covers how test-generation pipelines are built or where their oracles fail, which makes the outcome new; survivor-feedback-test-generation-scores and unrepairable-generated-tests-wrong-oracles restored and attached here
- 2026-11-16 f-fix-b55: statement names the three parts the source ranks, intent summary first and survivor feedback last (verifier fix-b55, log 9019)
- 2026-11-16 f-fix-b59: overlaps relation to the new repaired-variants-as-differential-oracle (verifier fix-b59, log 9672); statement unchanged
- 2026-11-17 b94: refined with the CURE repo note; statement unchanged
- 2026-11-23 b181: refined with the ChatUniTest repo study; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/2 (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md); reviewer-accepted wording (review/verification-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
