# Store index (small)

17 problem hubs, 166 ideas. Idea slugs only, by hub; indent = child idea. Statements are not listed here: run ./sb find "<what the item says>" and read each candidate file in full before deciding.

## agent-changes-what-steers-it
- agent-writable-state-is-attack-surface
- gates-erode-redundant-safeguards
- hacks-spread-between-agents
- retry-only-on-the-cause
- selective-repair
- snapshot-before-destructive-action
- write-provenance-gate

## agent-oversteps-its-limits
- agent-inherits-ambient-capabilities
- agent-output-is-hostile-at-copy-out
- fixed-boundary-over-approvals
- guard-the-boundary-out-of-reach
  - guard-fails-closed
    - required-set-from-pinned-source
  - judgment-only-narrows-the-guard
- limits-outside-the-agent
- restraint-needs-a-missing-permission
- self-granted-gate-exceptions-pile-up

## context-budget
- bound-durable-records
- generation-unit-size-matters
- keep-loaded-context-small
  - small-always-loaded-layer
- knowledge-moves-between-layers
- learn-the-context-policy
- persist-state-before-context-loss
  - one-unit-per-fresh-session
- scaffolding-expires-with-the-model
- tool-interface-is-context
  - consolidate-tools-by-task

## derived-memory-drifts
- append-only-memory
- derived-knowledge-checkable-against-origin
  - derive-from-raw-not-prior-summaries
  - note-what-the-record-lacks
    - hand-notes-hold-what-rarely-changes
  - raw-value-summary-key

## ground-truth-unknown
- evaluate-memory-over-time
- label-independent-of-compared-systems
- planted-ground-truth

## memory-recall-misses
- check-ranking-by-order
- hybrid-retrieval
- memory-can-raise-task-outcomes
- memory-index-retrieve-read
  - reading-is-a-stage
- memory-timing-schedule

## misleading-scores
- benchmark-contamination
- check-the-scoring-instrument
- cost-beside-accuracy
- count-feedback-rounds
- error-analysis-before-evaluators
- freeze-memory-before-scoring
  - bound-eval-sandbox-by-information
- holdout-matches-the-claim
- judge-run-monitors-within-task
- no-weighted-composite-score
- obligations-before-prohibitions
- open-output-over-multiple-choice
- pass-on-one-platform-not-another
- passing-code-still-erodes
- preregister-runs-keep-failures
- report-repeat-success
- report-the-tail-beside-the-median
- score-decisions-as-made
- score-each-demand
- score-final-state
- small-gaps-need-intervals
  - judge-eval-by-signal-to-noise
  - many-comparisons-inflate-the-best
  - small-n-needs-exact-intervals
  - vary-noise-sources-across-repeats
  - zero-count-bounds-the-rate
- test-defenses-against-adaptive-attackers
- test-model-output-readers-with-real-shapes
- test-under-users-conditions
- trivial-baseline-beside-skewed-scores

## missing-information
- abstain-when-unsupported
  - ask-before-acting-when-ambiguous
    - find-ambiguity-by-divergent-readings
    - prompt-makes-asking-expected
- build-on-what-the-workspace-holds
- deliver-messages-when-agent-idle
- give-the-located-target
- notify-owner-only-when-needed-or-ended
- same-model-swarms-fail-together
- scope-permission-wording
- share-full-traces-between-agents
  - handoff-keeps-words-loses-force
- single-writer-agents
- tool-output-states-its-limits

## repeated-mistakes
- enforce-advice-at-action-points
- feedback-names-the-failure
- fix-the-class-at-a-shared-point
- freeze-accepted-stages
- induce-routines-from-successes
- verbal-reflection-on-failure
  - practice-on-self-made-tasks

## self-improvement-stalls
- build-on-the-surviving-parent
- reflect-only-on-fixable-failures
  - localize-the-edit-site
- regularize-search-moves
- rescore-earlier-tasks-after-evolving
- search-from-an-archive
  - evolve-the-mutation-instructions
  - mutation-reads-the-population
  - promote-loosely-select-at-the-end
- search-memory-as-tested-factors
- search-on-denser-proxy
- select-changes-with-the-deployed-agent

## stale-or-conflicting-facts
- memory-fit-for-use
  - drop-stale-before-exposure
    - propagate-invalidation
- state-precedence-between-instruction-files

## store-fills-with-the-wrong-things
- capture-now-organize-later
- note-is-a-bet
  - checks-judged-by-action
  - exceptions-retire-by-check
  - gate-writes-by-expected-lifespan

## unattributed-results
- ablation-ladder
- attribute-by-run-boundary
- fix-the-flaky-head
- flaky-defect-sits-in-the-test
- fork-state-per-stage
- judge-part-changes-by-whole-run
- label-first-unrecoverable-step
- record-harness-version
- separate-retrieval-from-use
- small-shards-localize-failures
- tests-own-their-data
- time-bound-measures-the-platform
- wait-on-the-condition-not-time

## unchecked-verdicts
- bind-check-to-hash
- grader-surfaces-uncertainty
- green-steps-or-the-agent-cheats
- grow-the-harness-from-agent-asks
- independent-verifier
  - agree-done-before-work
  - checker-sees-intent-not-code
  - grade-by-world-evidence
    - completeness-query-before-work
  - judge-criteria-over-judge-model
  - measure-checker-on-a-panel
    - check-new-tests-for-flakiness
  - self-correction-needs-external-signal
    - debug-from-runtime-facts
    - flaky-results-mislead-agents
    - refine-to-green-overfits
- keep-detectors-out-of-the-objective
- own-unchecked-output-compounds
- pair-guides-with-sensors
- quote-bound-judgment
- review-checks-correctness-not-need
- review-only-the-anomalies
- run-the-change-to-verify
- union-of-checkers-catches-more

## untrusted-input-steers-the-agent
- content-keeps-its-trust-tier
- keep-private-values-out-of-context
- lethal-trifecta

## wasted-model-calls
- deliver-before-the-human-acts
- deterministic-baseline-first
  - answers-code-reads-go-through-typed-tools
  - gate-only-when-checks-pay
- match-compute-to-difficulty
- precompute-before-the-question
- separate-solving-from-formatting
- spend-before-the-run

## work-split-across-agents
- cap-parallel-agents-at-the-constraint
- fan-out-only-for-separable-work
- parallel-tasks-collide-in-shared-files

