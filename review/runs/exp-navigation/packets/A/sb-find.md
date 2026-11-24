## ideas
 35.6 hand-notes-hold-what-rarely-changes: A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-c
 33.8 keep-agent-operated-processes-as-code: Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in
 31.3 tell-agent-pre-existing-failures: An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-w
 29.2 scope-model-reviewer-to-narrow-checks: Scope a model code reviewer to narrow, named checks rather than an open request to review everything.
 28.9 note-what-the-record-lacks: When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternati
 28.7 score-each-demand: A task can pass while specific demands given to the agent, such as a rule or a skill's requirement, are silently dropped. Score each demand as checked
 27.0 checker-sees-intent-not-code: A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give i
 26.8 controlled-language-for-agent-read-text: Text an agent or downstream system must parse with no human to resolve ambiguity, such as tool descriptions, error messages, inter-agent instructions 
## evidences
 33.4 reprompt-objective-at-idle -> enforce-advice-at-action-points: At each point where the agent goes idle, re-prompt it with the objective wrapped in tags marked as data, plus fixed goal-mode rules, so a long task ke
 33.4 template-rewrite-lost-qualifiers -> share-full-traces-between-agents: Two reader/decision studies of a document-template change (4 cases, then 5) both rejected the candidate: its documents lost contract qualifiers, moved
 32.6 coverage-selection-with-safety-rules -> guard-fails-closed: Rerun only tests whose recorded executed code changed, fastest first, and keep safety rules: new tests always run, last-failed tests always run, and a
 32.3 head-tail-cut-test-log -> reduce-bulky-input-before-the-model-reads-it: Before an analyst reads a test log over 600 lines, keep the first and last halves of that budget, numbered, with an omission marker; show the eval scr
 31.9 green-on-main-keeps-queue-head -> parallel-tasks-collide-in-shared-files: Order parallel pull requests oldest first, but a PR already testing or green on the current main keeps the head; others wait, told their place, and a 
 31.5 fragments-clear-appends-not-edits -> parallel-tasks-collide-in-shared-files: Of 9 merge conflicts read in a shared requirements table, 6 were two branches appending rows at the tail of one section and 3 had both sides editing t
 30.6 compaction-summary-fixed-headings -> persist-state-before-context-loss: Write compaction summaries, or the handoff written at compaction, under fixed headings, such as Goal, Instructions, Progress, Relevant Artifacts, Next
 30.1 guarded-failed-part-rerun -> retry-only-on-the-cause: Rerun only the failed parts of a change's CI, and refuse when the change's head no longer matches the approved commit or when any failure log names a 
## ideas the top evidence attaches to: enforce-advice-at-action-points (2), parallel-tasks-collide-in-shared-files (2), deterministic-baseline-first (2), share-full-traces-between-agents (1), guard-fails-closed (1), reduce-bulky-input-before-the-model-reads-it (1)
