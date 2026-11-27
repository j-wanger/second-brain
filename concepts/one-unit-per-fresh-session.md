---
name: Long work resumes from durable continuation records
aliases: [incremental sessions, feature list loop, initializer and coding sessions]
kind: process
parent: persist-state-before-context-loss
theme: harness-engineering
io: {input: "a task longer than one context window", operation: "keep durable continuation records (units, status, outstanding actions, evidence to resume) and resume from them, in a fresh session where that helps", output: "progress recoverable from those records, with unsaved or uncertain work made clear"}
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: generation-unit-size-matters, type: overlaps, why: "shared: the unit of work per step changes the result; differs: here units and their status are kept in durable records so work can resume"}
---
For work longer than one context window, keep the continuation state in durable records (units, status, outstanding actions, evidence to resume) so a later session can resume; start fresh sessions where they help, not automatically per unit.

## Implementations
- notes/items/ghuntley-com-ralph.md: repomirror's fresh-process loop made about 1,100 commits across six ports for under $800 (field report; quality unmeasured)
- notes/items/gh-humanlayer-12-factor-agents.md: keep each agent to about 3-10 steps, at most about 20, inside a mostly deterministic workflow, since models lose focus as context grows (asserted, unmeasured)
- notes/items/arxiv-org-abs-2610-36254.md: scheduled agents with standing objectives each read a shared board (issues, PRs, checks, reviews), do one bounded task and exit; only board traces carry over, with no dedicated orchestrator (unmeasured sufficiency claim)
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: vendor docs give the multisession pattern: initializer writes a progress log, feature checklist and startup-script pointer; each session reads them first, updates the log before ending, marks a feature done only after end-to-end verification (unmeasured)
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: an initializer writes a 200+ test JSON feature list, init script and progress file; each later fresh session implements one feature, flips its flag and commits; JSON chosen because the model edits it less freely (unmeasured)
- notes/items/ghuntley-com-ralph.md: the Ralph loop reruns the agent as a new process each pass, loading the same specs, plan and agent file and working one item, never compacting; a plugin variant re-feeding the prompt through a Stop hook in one session accumulates context instead (inferred from secondary sources)
- +1 more like these: notes/items/gh-automazeio-ccpm.md (CCPM keeps numbered task files with status and depends_on frontmatter, synced to issues, so any session, agent or human can pick up a task (unmeasured))
- +1 more like these: notes/items/gh-gastownhall-beads.md (Beads replaces markdown TODO plans with an issue database plus dependency edges; the agent asks for unblocked work, claims an item and closes it, with blocked state recomputed on every write (no outcome evaluation))
- sources/repos/anthropics__claude-quickstarts.md: an initializer session writes a 200-item feature list; each fresh coding session takes the next failing feature and may change only its passes field (unmeasured)
- sources/repos/frankbria__ralph-claude-code.md: the loop prompt allows one task per loop and caps testing at about 20% of effort (unmeasured)
- sources/repos/gastownhall__beads.md: the skill's test for a task note is whether a fresh instance could resume the work from the description alone; if not, add implementation details (unmeasured)
- sources/repos/github__spec-kit.md: Spec Kit's docs blame long runs' lost plan and ignored tasks on a filling window; each run is scoped to a task range or phase, finished tasks are marked [X] in tasks.md and the next run resumes (unmeasured)
- sources/repos/github__spec-kit.md: for a feature too large for one window, Spec Kit's docs escalate: cap tasks per run, then sub-agents, then both, then sub-specs with immutable IDs, recursing only as deep as needed (unmeasured)
- sources/repos/javierbrea__eslint-plugin-boundaries.md: multi-session work runs from an index and self-contained phase files; each phase first re-reads sources and rewrites the plan, its status line rewritten, never appended, and settled decisions not reopened (unmeasured)
- sources/repos/microsoft__Loopsbench.md: when a run ends on its own, the harness starts a fresh session with the full task plus completed and remaining requirement slugs, until coverage is complete; a session may work on several units (unmeasured)
- sources/repos/neul-labs__grite.md: an agent playbook: at startup pull state and list open work, select exactly one issue, post a plan comment before coding, checkpoint after milestones and post verification notes before closing (unmeasured)
- sources/repos/rfa-rodrigo__SDD---Template.md: each task goes to a fresh executor subagent with only its task block, no spec, plan or conversation; a task that is not self-sufficient is reported, and the orchestrator never writes code (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's long-running harness post; persist-state-before-context-loss is the general case, this adds the unit list and one-unit sessions
- 2026-11-16 f-b52: fresh-session-per-task-beat-one-session (evidence+) attached from Gungnir (verifier b52, missed item); statement unchanged
- 2026-11-16 b60: refined with 12-Factor Agents; statement unchanged
- 2026-11-16 b65: refined with the Instant Software Factories case study; statement unchanged
- 2026-11-16 f-b62: loop-agents-declared-done-demos-failed attached as evidence- (Ralph loop agents declared ports done while demos failed), so the statement drops 'or declares done early', which the loop did not prevent; repomirror line moved here from the dropped finding fresh-loop-ports-cheap (verifier b62, logs 9599, 9600)
- 2026-11-17 b72: refined with Beads; statement unchanged
- 2026-11-17 b73: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b74: refined with the Claude memory tool docs; statement unchanged
- 2026-11-17 b74: ready-list-from-dependency-graph (technique) attached from tk (wedow/ticket); statement unchanged
- 2026-11-17 f-m-b71: verifier m-b71 (logs 11514-11516): the CCPM, Beads and memory tool docs lines restored verbatim, losing no claim; CCPM and Beads kept as uncounted '+1 more' lines so the body fits the cap; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 f-b93: OpenSpec repository line removed (verifier b93, log 13783): one long session that survives compaction realizes the parent persist-state-before-context-loss, not this fresh-session loop; moved there
- 2026-11-17 b113: refined with the claude-quickstarts repository; statement unchanged
- 2026-11-17 b125: refined with the Ralph repo study; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-17 b127: outside-waits-as-blocking-tasks (technique) attached from the beads repo study; statement unchanged
- 2026-11-17 b127: fresh-triage-agent-per-tick (technique) attached from the Gas Town repo study; statement unchanged
- 2026-11-17 b128: refined with the Spec Kit repo study; statement unchanged
- 2026-11-17 b128: refined with the Spec Kit repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17407): Ralph repo line removed; Ralph resumes one session across loops by default, so it is not a loop of fresh sessions; statement unchanged
- 2026-11-17 b131: Implementations line from the 12-factor agents repo study
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-18 f-b131: humanlayer__12-factor-agents line removed (verifier b131, log 18140): the new line is the same factor 10 claim from the same repository
- 2026-11-18 b140: Implementations line from the LoopsBench repo study; statement unchanged
- 2026-11-18 b143: refined with the grite repo study; statement unchanged
- 2026-11-18 f-b140: verifier b140 (log 19177): LoopsBench line moved to the parent persist-state-before-context-loss; its sessions attempt every requirement, not one unit each; statement unchanged
- 2026-11-18 b149: fresh-subprocess-loop-shell-stop (technique) attached from the pi-hooks repo study; statement unchanged
- 2026-11-18 b152: refined with the SDD template repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/4 (sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md); reviewer-accepted wording (review/harness-engineering-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): io.operation; io.output; relation why (to generation-unit-size-matters)
