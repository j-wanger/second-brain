# Changes since the reading was written (c803032d), theme harness-engineering

## New ideas in this theme
- [[size-the-step-cap]] Set an agent's step cap from the step counts its successful runs of the task need, not a default: a cap below that need decides the result, while one far above it mostly adds cost.

## Cited ideas no longer live

## Cited ideas whose attached evidence changed (+ added, - removed; findings and techniques)
- [[agent-writes-programs-over-tools]]: 4 added, 4 removed: +code-only-tool-cost-sign-flipped (mixed); +code-tool-batched-only-for-parallel-callers (mixed); +filter-tool-results-in-code (technique); +programmatic-tool-calls-cut-tokens (evidence+); -code-only-tool-cost-sign-flipped (evidence+); -code-only-tool-cost-sign-flipped (evidence-); -code-tool-batched-only-for-parallel-callers (evidence+); -code-tool-batched-only-for-parallel-callers (evidence-)
- [[answers-code-reads-go-through-typed-tools]]: 2 added, 2 removed: +child-told-final-message-is-return-value (technique); +json-format-reask-rare (mixed); -json-format-reask-rare (evidence+); -json-format-reask-rare (evidence-)
- [[check-a-setting-by-its-effect]]: 5 added, 2 removed: +audit-loop-exits-from-ledger (technique); +documented-compression-disabled-in-code (evidence+); +grader-fixes-kept-the-ranking (mixed); +requested-model-ignored (evidence+); +sandbox-flags-weaker-than-named (mixed); -grader-fixes-kept-the-ranking (evidence+); -sandbox-flags-weaker-than-named (evidence+)
- [[check-agent-config-in-code]]: 1 added, 0 removed: +skill-docs-reachable-from-entry (technique)
- [[consolidate-tools-by-task]]: 3 added, 4 removed: +flag-overlapping-skill-descriptions (technique); +free-choice-edit-tools-never-worst (mixed); +tool-menu-hurt-weak-model-not-strong (mixed); -free-choice-edit-tools-never-worst (evidence+); -free-choice-edit-tools-never-worst (evidence-); -tool-menu-hurt-weak-model-not-strong (evidence+); -tool-menu-hurt-weak-model-not-strong (evidence-)
- [[coverage-then-selection]]: 3 added, 0 removed: +oracle-gated-retry-stages (evidence+); +oracle-mode-shields-correct-code (evidence+); +rubric-selection-beat-agent-tests (evidence+)
- [[dont-prescribe-the-investigation]]: 2 added, 2 removed: +plain-agent-matched-heavier-scaffolds-on-retrieval (mixed); +workflow-prompt-hurt (evidence+); -plain-agent-matched-heavier-scaffolds-on-retrieval (evidence+); -plain-agent-matched-heavier-scaffolds-on-retrieval (evidence-)
- [[fan-out-only-for-separable-work]]: 2 added, 2 removed: +multi-agent-15x-chat-tokens (evidence+); +two-proposers-no-better-than-one (mixed); -two-proposers-no-better-than-one (evidence+); -two-proposers-no-better-than-one (evidence-)
- [[learn-provider-limits-from-responses]]: 2 added, 0 removed: +empty-tool-description-rejected (evidence+); +shrink-limit-on-overflow-error (technique)
- [[match-compute-to-difficulty]]: 2 added, 4 removed: +routers-small-gain-some-below-best-single (mixed); +task-difficulty-predicted-coarsely (mixed); -routers-small-gain-some-below-best-single (evidence+); -routers-small-gain-some-below-best-single (evidence-); -task-difficulty-predicted-coarsely (evidence+); -task-difficulty-predicted-coarsely (evidence-)
- [[parallel-tasks-collide-in-shared-files]]: 1 added, 0 removed: +grade-team-by-integrated-patch (technique)
- [[retry-only-on-the-cause]]: 2 added, 0 removed: +regrade-without-rerunning-agent (technique); +shrink-proposer-input-on-overflow (technique)
- [[same-model-swarms-fail-together]]: 1 added, 2 removed: +second-same-model-reviewer-added-little (mixed); -second-same-model-reviewer-added-little (evidence+); -second-same-model-reviewer-added-little (evidence-)
- [[share-full-traces-between-agents]]: 1 added, 0 removed: +inherited-trace-raises-step-cost (mixed)
- [[single-writer-agents]]: 2 added, 0 removed: +parallel-writers-built-a-compiler (evidence-); +subagent-gains-only-on-longest-tasks (evidence-)
- [[small-model-for-narrow-helpers]]: 3 added, 4 removed: +fine-tuned-small-judge-beat-large (mixed); +no-hint-cases-for-model-downgrade (technique); +trained-small-flagger-beat-prompted-base (mixed); -fine-tuned-small-judge-beat-large (evidence+); -fine-tuned-small-judge-beat-large (evidence-); -trained-small-flagger-beat-prompted-base (evidence+); -trained-small-flagger-beat-prompted-base (evidence-)
- [[steer-stalls-with-questions]]: 1 added, 0 removed: +branches-seeded-from-one-step (evidence+)
- [[warm-cache-only-when-it-pays]]: 1 added, 0 removed: +prefix-cache-expires-after-idle-gaps (evidence+)

## Ideas of this theme not cited (signed ones must be cited)
- [[size-the-step-cap]]
