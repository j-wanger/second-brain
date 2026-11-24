# Second Brain decisions index (frozen 2026-11-24)
Status: every decision is `proposed` (none owner-agreed yet). Ideas the owner signed off are those with state "agreed" in
consumption/agreed.json (only while the idea's current statement matches the signed one); a proposed decision page does not
make its ideas agreed. Read decision files for Default, Why, Changes when and Open notes; concepts/<slug>.md and evidence/
for support and limits.
Hindsight note: the store includes lessons learned after these checkpoints, some from this project. Use what applies, and say
where a principle's evidence does not fit this case.
- decisions/agent-boundaries/01-what-can-the-agent-reach-without-asking.md [proposed] Q: What can the agent reach without asking?
  Principle: Give the agent only the credentials, tools and data access its current task and asker need, and have it use the least powerful held tool that does the job.
- decisions/agent-boundaries/02-how-does-the-agent-use-a-secret-without-holding-its-value.md [proposed] Q: How does the agent use a secret without holding its value?
  Principle: Keep secret values out of the agent's context, environment and transcripts, letting a host-side proxy or broker insert them for allowed destinations, rather than relying on redaction or instructions.
- decisions/agent-boundaries/03-how-is-the-agent-contained-during-a-run-instead-of-approving.md [proposed] Q: How is the agent contained during a run instead of approving each action?
  Principle: Contain the agent during a run with a fixed filesystem and network boundary it works freely within, rather than approving each action, and treat everything copied back out as hostile.
- decisions/agent-boundaries/04-which-actions-still-get-a-per-action-gate.md [proposed] Q: Which actions still get a per-action gate?
  Principle: Gate per action only a written list of high-risk actions, always including irreversible ones, each cleared only by the person's current words naming the dangerous step.
- decisions/agent-boundaries/05-where-do-the-agent-s-restraints-budget-stop-switch-and-autho.md [proposed] Q: Where do the agent's restraints, budget, stop switch and authority ceiling live?
  Principle: Hold refusals, budgets, stop switches and the agent's own permission ceiling in a mechanism it cannot edit, skip or disable, checked before the action, not in instruction text.
- decisions/agent-boundaries/06-what-does-a-guard-do-when-it-cannot-check-or-when-model-judg.md [proposed] Q: What does a guard do when it cannot check, or when model judgment beside it disagrees?
  Principle: A guard before consequential actions errs toward deny: it blocks when it cannot read or compute its input, and model judgment beside it may add denials but never clears one.
- decisions/agent-boundaries/07-how-is-untrusted-input-kept-from-steering-consequential-acti.md [proposed] Q: How is untrusted input kept from steering consequential actions?
  Principle: If an agent reads private data, reads attacker-influenced content and can send data out, remove one of the three or ensure untrusted input cannot trigger a side-effecting action.
- decisions/agent-boundaries/08-who-may-write-the-instructions-config-and-code-an-agent-load.md [proposed] Q: Who may write the instructions, config and code an agent loads to steer itself?
  Principle: Let an agent load instructions, config, skills, hooks and tooling only in a version a person or outside check admitted; the agent never writes the copies it loads.
- decisions/agent-memory/01-should-the-product-build-a-memory-store-or-send-the-raw-hist.md [proposed] Q: Should the product build a memory store, or send the raw history?
  Principle: Send the raw history whole while it fits the model's measured effective context; build a memory store only where it beats that, on your own eval, in accuracy or cost.
- decisions/agent-memory/02-which-sources-may-write-to-memory-and-how-are-entries-from-u.md [proposed] Q: Which sources may write to memory, and how are entries from untrusted sources handled?
  Principle: Record each memory entry's origin and admit it only from a trusted origin, or label it untrusted on every read; keep untrusted entries out of summaries and approvals.
- decisions/agent-memory/03-which-candidate-entries-are-worth-admitting-to-memory.md [proposed] Q: Which candidate entries are worth admitting to memory?
  Principle: Admit a written memory entry only when a future session would act differently because of it and no existing record the agent would consult, such as the code, repository or logs, already shows it; views rebuilt from a record are not admitted entries.
- decisions/agent-memory/04-what-form-is-memory-kept-in-and-what-is-the-authority.md [proposed] Q: What form is memory kept in, and what is the authority?
  Principle: Keep the raw record as the authority: retrieval returns raw text, and every summary or extracted fact links back to its source and never replaces it.
- decisions/agent-memory/05-how-is-memory-changed-and-how-are-outdated-entries-kept-from.md [proposed] Q: How is memory changed, and how are outdated entries kept from the agent?
  Principle: Change memory only by adding entries and retiring old ones, never rewriting entry text in place, and filter retired, superseded or invalid entries out before the agent reads memory.
- decisions/agent-memory/06-how-does-memory-enter-the-agent-s-context-and-through-what-s.md [proposed] Q: How does memory enter the agent's context, and through what search?
  Principle: Let the agent fetch memory itself through searches it runs, repeatedly and on request, rather than injecting memory into every turn.
- decisions/agent-memory/07-how-do-runs-become-reusable-lessons-and-how-far-may-a-lesson.md [proposed] Q: How do runs become reusable lessons, and how far may a lesson reach?
  Principle: Distil runs, failures with their fixes included, into lessons stating the class behind them and where they must not fire, and test them against the raw runs.
- decisions/agent-memory/08-when-is-a-memory-entry-retired-and-how-is-a-cleanup-judged.md [proposed] Q: When is a memory entry retired, and how is a cleanup judged?
  Principle: Retire a memory entry when outcomes with it are worse, never merely for going unused, and score each cleanup on wrongful removals as well as wrongful retentions.
- decisions/context-engineering/01-what-does-the-agent-get-on-every-turn-and-what-does-it-fetch.md [proposed] Q: What does the agent get on every turn, and what does it fetch on request?
  Principle: Load every turn only instructions, which instruction source wins, pointers to the rest and, under a step or spend cap, used-against-cap; the agent fetches everything else through tools.
- decisions/context-engineering/02-who-may-delete-or-cut-instruction-text-and-on-what-evidence.md [proposed] Q: Who may delete or cut instruction text, and on what evidence?
  Principle: Cut instruction text only with a person's approval or a behaviour check that includes hard tasks and a weaker model.
- decisions/context-engineering/03-how-is-instruction-text-worded.md [proposed] Q: How is instruction text worded?
  Principle: Match each instruction's form to its failure (ban, recipe or required slot), place it before long reference text, state it plainly, and make examples obey it.
- decisions/context-engineering/04-what-task-specific-facts-is-the-agent-handed-before-it-start.md [proposed] Q: What task-specific facts is the agent handed before it starts?
  Principle: Hand the agent facts it would otherwise guess: which tests or checks already fail, which existing parts to build on, and an edit location where tested to help.
- decisions/context-engineering/05-how-is-tool-and-command-output-shaped-before-the-model-reads.md [proposed] Q: How is tool and command output shaped before the model reads it?
  Principle: Before the model reads tool or search output, reduce it to what the task needs, keep errors and edges, and mark every cap, cut or estimate in the text.
- decisions/context-engineering/06-how-does-the-agent-read-what-it-retrieved-and-when-does-it-s.md [proposed] Q: How does the agent read what it retrieved, and when does it stop searching?
  Principle: Read retrieved items in a separate step that may answer "nothing relevant", and search again only for a missing required fact, never to polish wording or add examples.
- decisions/context-engineering/07-how-does-the-running-context-change-as-a-session-goes-on-fil.md [proposed] Q: How does the running context change as a session goes on, fills up or fixates?
  Principle: Append to history and never silently rewrite what the model saw; drop or compact context only as an explicit step, after writing what must survive to durable storage.
- decisions/context-engineering/08-what-does-the-agent-do-when-task-information-is-missing-or-a.md [proposed] Q: What does the agent do when task information is missing or ambiguous?
  Principle: When no reading is likeliest and the answer changes the output, ask one question aimed at that unknown; otherwise act on the likeliest reading, record it and finish unblocked work.
- decisions/context-engineering/09-when-nothing-measures-a-wording-change-is-a-false-cue-remove.md [proposed] Q: When nothing measures a wording change, is a false cue removed or an instruction added?
  Principle: When nothing measures how a wording change alters behaviour, fix a failure caused by a false cue by removing the cue, not by adding an instruction.
- decisions/evaluation/01-where-do-evaluators-and-eval-tasks-come-from.md [proposed] Q: Where do evaluators and eval tasks come from?
  Principle: Build evals from read failures: categorise real failed runs, fix plain bugs directly, and turn remaining failure categories into evaluators, regression tasks and failure-targeted synthetic inputs.
- decisions/evaluation/02-how-is-task-difficulty-gauged-and-how-are-tasks-banded-by-si.md [proposed] Q: How is task difficulty gauged, and how are tasks banded by size and horizon?
  Principle: Band tasks by size and horizon, report results per band, and gauge difficulty by measured agent outcomes and spent budget rather than author labels or human completion time.
- decisions/evaluation/03-what-does-the-score-measure-and-what-is-reported-beside-it.md [proposed] Q: What does the score measure, and what is reported beside it?
  Principle: Make the headline score what the agent must achieve, judged on final state and open-ended output per task class; report diagnostics beside it, never instead of it.
- decisions/evaluation/04-can-the-test-carry-the-claim-made-from-it.md [proposed] Q: Can the test carry the claim made from it?
  Principle: Hold out data as general as the claim, and before scoring close the routes by which test answers, shortcuts or evaluation cues could raise the score.
- decisions/evaluation/05-when-can-the-gold-answers-scoring-instrument-and-run-record.md [proposed] Q: When can the gold answers, scoring instrument and run record be trusted?
  Principle: Trust a score only from an instrument checked before scoring: independent gold answers, registered runs and invariant-tested grading code, with each outcome kept with its harness and model version.
- decisions/evaluation/06-how-sure-is-a-score-and-how-many-runs-and-labels-does-it-nee.md [proposed] Q: How sure is a score, and how many runs and labels does it need?
  Principle: Report every score with its uncertainty from repeats or intervals, and correct for multiplicity or re-score on fresh runs before trusting the best of many variants.
- decisions/evaluation/07-how-is-a-gain-credited-to-a-change.md [proposed] Q: How is a gain credited to a change?
  Principle: Credit a gain to a change only against a control that differs in that change alone, including budget and run setup, and report cost beside accuracy.
- decisions/evaluation/08-what-must-be-measured-in-real-use-rather-than-in-offline-eva.md [proposed] Q: What must be measured in real use rather than in offline evals?
  Principle: Measure what exists only in use, such as granted autonomy, oversight and time saved, from observed deployment and randomized timing, not offline evals or user self-report.
- decisions/evaluation/09-how-are-recovery-and-handoff-paths-that-real-runs-seldom-rea.md [proposed] Q: How are recovery and handoff paths that real runs seldom reach evaluated?
  Principle: Force the paths a capable agent seldom enters: plant a fault the product's own check must catch, and score a successor resuming half-done work beside uninterrupted solve rate.
- decisions/harness-engineering/01-which-steps-run-as-code-rather-than-model-calls.md [proposed] Q: Which steps run as code rather than model calls?
  Principle: Run each step as code unless a model call measurably beats the code version on your tasks, and gate any paid model step behind cheap code checks.
- decisions/harness-engineering/02-how-does-model-output-enter-code-and-how-is-that-seam-tested.md [proposed] Q: How does model output enter code, and how is that seam tested?
  Principle: Take any short answer that code acts on, such as a verdict or a choice among options, from typed tool-call fields, not by parsing a text format.
- decisions/harness-engineering/03-how-much-of-a-capable-agent-s-procedure-does-the-harness-scr.md [proposed] Q: How much of a capable agent's procedure does the harness script?
  Principle: For a capable model on investigative work, constrain what it may touch and check what it returns rather than scripting its steps, stages or role pipeline.
- decisions/harness-engineering/04-how-does-long-or-failed-work-keep-its-progress.md [proposed] Q: How does long or failed work keep its progress?
  Principle: Keep accepted work outside any one session and redo only what failed: long work runs as listed units, one per fresh session, each accepted only by a check.
- decisions/harness-engineering/05-what-tool-surface-does-the-agent-get.md [proposed] Q: What tool surface does the agent get?
  Principle: Offer a few task-shaped tools, and make any action the harness must gate, render, audit or parallelize a typed tool rather than a shell string.
- decisions/harness-engineering/06-how-are-model-tier-inference-compute-and-run-limits-set-for.md [proposed] Q: How are model tier, inference compute and run limits set for each role?
  Principle: Set each role's model tier, extra inference compute, and each run's step, clock-time and latency limits from measurements on your own tasks, never from defaults or the agent's own estimate.
- decisions/harness-engineering/07-when-to-add-sub-agents-and-who-writes-each-part.md [proposed] Q: When to add sub-agents, and who writes each part?
  Principle: Split work across agents only where it separates, and let exactly one agent write each part; other agents contribute review, answers or gathered results, not edits.
- decisions/harness-engineering/08-how-do-agents-running-at-once-on-separate-tasks-avoid-confli.md [proposed] Q: How do agents running at once on separate tasks avoid conflicting?
  Principle: Run concurrent agents in separate working copies, capped at the scarcest shared resource, with a shared view of each other's actual work and a check of the merged result.
- decisions/harness-engineering/09-when-does-a-message-reach-a-busy-agent-or-a-person.md [proposed] Q: When does a message reach a busy agent or a person?
  Principle: Deliver messages when recipients can use them: to a busy agent at a safe point or queued, never dropped; to a person, only when the agent needs them or ends.
- decisions/harness-engineering/10-how-does-the-harness-supervise-the-guards-detectors-and-proc.md [proposed] Q: How does the harness supervise the guards, detectors and processes around a running agent?
  Principle: Supervise running work from outside its loop: treat a guard's or detector's silence as failure and verify each setting by its observed effect.
- decisions/harness-engineering/11-what-does-an-agent-continuing-another-s-work-receive.md [proposed] Q: What does an agent continuing another's work receive?
  Principle: Give an agent that continues another's work the earlier turns and tool calls verbatim, not a summary or only the task message.
- decisions/improving-the-harness/01-what-triggers-a-harness-change-and-where-is-the-fix-made.md [proposed] Q: What triggers a harness change, and where is the fix made?
  Principle: Drive harness changes from signals in real use, captured from records rather than recall, and fix each failure class once at its shared point.
- decisions/improving-the-harness/02-should-the-agent-be-improved-by-changing-the-scaffold-or-the.md [proposed] Q: Should the agent be improved by changing the scaffold or the weights?
  Principle: Improve the agent through scaffold edits kept removable and scored one by one when traceable credit matters; weight changes can raise solve rates but hide which change earned a gain.
- decisions/improving-the-harness/03-how-does-a-prompt-or-harness-search-draft-each-new-candidate.md [proposed] Q: How does a prompt or harness search draft each new candidate?
  Principle: Have each candidate rewrite the best so far rather than the seed when evaluations are few, and let the proposer read outcomes from every evaluated variant, not only the parent.
- decisions/improving-the-harness/04-what-is-the-proposer-told-about-the-task-and-about-how-candi.md [proposed] Q: What is the proposer told about the task and about how candidates are scored?
  Principle: Write known task rules into the seed and state the real objective and quality criteria in the proposer's prompts, but keep held-out cases, their answers and exploitable grader details from the proposer.
- decisions/improving-the-harness/05-what-evidence-accepts-a-candidate-change.md [proposed] Q: What evidence accepts a candidate change?
  Principle: Accept a candidate only on the shipping agent's runs over tasks the search never saw, gaining on the strict metric beyond run-to-run noise without regressing earlier task sets.
- decisions/improving-the-harness/06-what-may-go-into-the-objective-an-agent-or-harness-is-optimi.md [proposed] Q: What may go into the objective an agent or harness is optimized against?
  Principle: Keep misbehaviour detectors and unvalidated quality proxies out of any reward or selection an agent is optimized against; use them as alarms audited against held-out ground truth.
- decisions/improving-the-harness/07-how-does-an-accepted-change-go-live.md [proposed] Q: How does an accepted change go live?
  Principle: Give every live harness change a guard metric that triggers rollback, and run it in shadow first, promoting on real-session numbers, wherever its cost level requires staging.
- decisions/improving-the-harness/08-when-is-a-capability-aid-retired.md [proposed] Q: When is a capability aid retired?
  Principle: Record the failure and model each capability aid compensates for, and remove it for a model only when a re-test including hard tasks shows that failure has stopped.
- decisions/map/01-should-the-agent-run-a-task-unattended-or-should-a-person-st.md [proposed] Q: Should the agent run a task unattended, or should a person stay the author with the agent assisting?
  Principle: Delegate a task to an agent only when its result can be checked to the standard its cost of error requires; otherwise the person stays author and the agent assists.
- decisions/map/02-which-controls-should-an-agent-action-get-given-what-it-cost.md [proposed] Q: Which controls should an agent action get, given what it costs to get it wrong?
  Principle: Give each agent action the controls its cost of error requires, with a rule the agent cannot change deciding which actions count as irreversible.
- decisions/map/03-what-wins-when-the-automated-improvement-loop-and-a-safety-c.md [proposed] Q: What wins when the automated improvement loop and a safety control disagree?
  Principle: Never let the automated improvement loop remove, weaken or edit a safety or boundary control; all other scaffold it may change under the normal acceptance gate.
- decisions/review-surface/01-what-does-a-sign-off-item-or-approval-prompt-show-beside-the.md [proposed] Q: What does a sign-off item or approval prompt show beside the agent's output?
  Principle: Beside agent output a person signs off on, show what makes checking it cheaper than trusting it, such as its sources, not just the agent's explanation.
- decisions/review-surface/02-what-does-a-reviewer-of-agent-work-see-first-and-what-is-one.md [proposed] Q: What does a reviewer of agent work see first, and what is one step deeper?
  Principle: Present agent work for review in layers: the decision-relevant summary first and short, the full steps or trace one obvious step away.
- decisions/review-surface/03-how-is-a-review-queue-ordered-and-sized-for-the-reviewer-wor.md [proposed] Q: How is a review queue ordered and sized for the reviewer working through it?
  Principle: Shape a human sign-off queue for the reviewer's state, watching time on task and runs of similar items or approvals, since verdicts drift with both.
- decisions/review-surface/04-how-does-a-running-agent-show-its-state-to-a-person-waiting.md [proposed] Q: How does a running agent show its state to a person waiting on or working beside it?
  Principle: While a person waits on or works beside an agent, show its current state and its steps or intermediate results, rather than silence until the final answer.
- decisions/review-surface/05-how-is-a-review-surface-tested.md [proposed] Q: How is a review surface tested?
  Principle: Judge a review surface by reviewers' accuracy on items whose right verdict is known; speed, confidence and ratings can rise while accuracy does not.
- decisions/verification/01-what-does-done-mean-and-when-is-it-agreed.md [proposed] Q: What does done mean, and when is it agreed?
  Principle: Before work starts, agree in writing what done means, how it will be checked and whether the work should exist at all, and grade the work against that agreement.
- decisions/verification/02-who-checks-the-work-and-what-are-they-given.md [proposed] Q: Who checks the work, and what are they given?
  Principle: Have a checker other than the maker judge the work, deriving its expectations from intent, not the maker's code, trace or conclusions, and track how often it passes wrong work.
- decisions/verification/03-what-form-does-a-check-take.md [proposed] Q: What form does a check take?
  Principle: Match each check's form to its spec: example tests where each input has one expected output, property checks over generated inputs or recorded runs where correctness is a relation.
- decisions/verification/04-what-counts-as-evidence-for-a-verdict.md [proposed] Q: What counts as evidence for a verdict?
  Principle: Grade on the resulting state and on records the agent cannot write, not on the agent's own report.
- decisions/verification/05-when-and-on-which-bytes-is-an-agent-change-verified-before-i.md [proposed] Q: When, and on which bytes, is an agent change verified before it lands?
  Principle: Test each agent change before it merges, on the committed bytes, and bind every verdict to a hash of what it checked, voiding it on any later write.
- decisions/verification/06-where-are-standing-corrections-enforced.md [proposed] Q: Where are standing corrections enforced?
  Principle: Turn each standing correction that adds a step into a check at the moment it applies, able to send work back, rather than leaving it as advice.
- decisions/verification/07-what-does-a-revision-loop-get-back-from-a-check-and-what-dec.md [proposed] Q: What does a revision loop get back from a check, and what decides acceptance?
  Principle: Ground each revision loop in an outside check that names the failing case and is not flaky, and accept the result only on tests the loop never saw.
- decisions/verification/08-how-is-work-sized-and-routed-so-review-can-see-its-defects.md [proposed] Q: How is work sized and routed so review can see its defects?
  Principle: Shape agent work so a reviewer can see its defects: keep changes small and single-purpose, and of many cheap similar changes show a person only those code finds off-pattern.
- decisions/verification/09-how-do-you-know-a-check-can-be-trusted.md [proposed] Q: How do you know a check can be trusted?
  Principle: Trust a check only as far as it has been scored on labelled accept and reject cases in the setup it runs in, and re-score it when that setup changes.
- decisions/verification/10-how-is-a-test-suite-kept-so-its-failures-are-real-and-point.md [proposed] Q: How is a test suite kept so its failures are real and point to their cause?
  Principle: Keep test failures real and attributable: each test creates the data it asserts on, runs under users' conditions on every target platform, and flaky tests are fixed by impact.
- decisions/verification/11-when-is-a-check-or-exception-entry-reworded-demoted-or-retir.md [proposed] Q: When is a check or exception entry reworded, demoted or retired?
  Principle: Retire, demote or reword each check and exception entry by a stated condition that code checks: unacted findings also judged low-value for a check, its exit condition for an exception.
