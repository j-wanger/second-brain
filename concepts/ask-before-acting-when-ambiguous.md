---
name: Ask before acting when the task is ambiguous
aliases: [clarifying question, pre-action query]
kind: pattern
parent: abstain-when-unsupported
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: drop-stale-before-exposure, type: contrasts, why: stale confident memory suppresses the question}
  - {to: finish-unblocked-work-before-asking, type: overlaps, why: "shared: when an agent should ask about an unclear task; differs: this one asks one targeted question before acting, that one acts on the likeliest reading and asks first only when none is likeliest"}
---
Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once notes exist, because confident notes stop the agent asking.

## Implementations
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 tasks that need a clarifying question; agents mostly act without asking
- bound: notes/items/arxiv-org-abs-2605-14678.md: pi-Bench gives a targeted question the same credit as finding the need unasked, hiding the cost of asking
- bound: notes/items/gh-gastownhall-gastown.md: a restarted worker with assigned work is told to announce in one line and start without asking, since otherwise it announces itself and waits forever; fits only fully specified tasks (unmeasured)
- bound: sources/repos/OpenHands__benchmarks.md: an unattended eval harness answers any message to the user with a scripted reply to continue and never ask for help, and after 2 such replies offers the finish tool to give up (unmeasured)
- bound: sources/repos/frankbria__ralph-claude-code.md: a headless loop matches the agent's output against fixed question phrases and tells it next loop no human will answer, so pick the most conservative default and proceed (unmeasured)
- notes/items/arxiv-org-abs-2602-16173.md: PAHF agent may answer "Ask human", then stores the Q&A as a one-sentence note
- notes/items/gh-nicobailon-pi-subagents.md: a blocked child agent calls a supervisor tool with reason need_decision and waits for the parent's reply instead of guessing (unmeasured)
- notes/items/arxiv-org-abs-2602-10525.md: LHAW scores asking by pass-rate gain per question, so question quality, not count, decides the credit
- +11 more like these: notes/items/arxiv-org-abs-2605-14678.md; notes/items/gh-transluceai-docent.md; notes/items/arxiv-org-abs-2607-00711.md; notes/items/kiro-dev-docs-specs-concepts.md; notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md; notes/items/gh-xpropel-pi-remote.md; sources/repos/common-pattern__claudeflow.md; sources/repos/besionisrael__assure-harness.md; sources/repos/fallow-rs__fallow.md; sources/repos/meituan-longcat__vitabench-2.0.md; sources/repos/nrwl__nx.md
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench credits only questions that target a specific hidden intent; a generic 'any other preferences?' earns nothing
- notes/items/gh-transluceai-docent.md: Docent's rubric-refinement agent asks the user clarifying questions one at a time and reads the user's labels before each minimal revision (unmeasured)
- notes/items/arxiv-org-abs-2607-00711.md: ClarifyCodeBench claims noticing a missing fact and asking is a skill separate from coding, which reasoning does not buy; each turn must be code or one question
- notes/items/kiro-dev-docs-specs-concepts.md: an optional analysis pass over all requirements finds inconsistencies, ambiguities, unstated assumptions and missing edge cases and returns clarifying questions with suggested fixes (mechanism undocumented, unmeasured)
- bound: notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: an unattended overnight run stopped two minutes in to ask for a git branch name and waited all night; for trivia with no one to answer, pick a default, record it and continue (anecdote)
- notes/items/gh-xpropel-pi-remote.md: an ask_user tool waits 10-600 s, then returns 'unanswered: make a reasonable assumption, continue, and state it' and never throws, so the model does not retry (unmeasured)
- sources/repos/common-pattern__claudeflow.md: an unattended run's skill says to ask on the issue and stop where anything is unclear, proposing a default so the cheapest reply is yes, since its work merges unread (unmeasured)
- sources/repos/besionisrael__assure-harness.md: a case study seeds open spec gaps that no hidden test grades and scores whether each condition surfaces the question rather than resolving it silently (unmeasured)
- sources/repos/fallow-rs__fallow.md: before editing, open questions are sorted into fact (look it up), observable (probe a run) or decision (ask the maintainer once, with a recommended answer) (unmeasured)
- sources/repos/meituan-longcat__vitabench-2.0.md: the agent prompt says to confirm preference-based picks with the user but not to re-ask what memory already answers (unmeasured)
- sources/repos/nrwl__nx.md: the instruction file posts a plan first by default for analysis requests or ambiguity, and implements at once only on action verbs, with up to 3 more fix-and-retest tries (unmeasured)

## History
- 2026-11-15 b2: created from PAHF, partial overlap with abstain-when-unsupported
- 2026-11-15 s1: overlaps turned into parent (asking is one way of saying the information is missing); statement cut to what it adds
- 2026-11-15 b3: refined with pi-Bench; statement adds that the question targets a specific unknown, since generic questions surface nothing
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; agents skip the question by default
- 2026-11-16 s2: hub review v2 applied (signed off): hub missing-information
- 2026-11-16 b9: test-misses-are-information-gaps and outcome-clarification-gain (evidence+) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b9: weak-primary-cannot-escalate (evidence-) attached from Cognition's multi-agent posts; statement unchanged
- 2026-11-16 b14: refined with pi-subagents; statement unchanged
- 2026-11-16 b20: no-pass-without-deciding-fact (evidence+) attached from ECC; statement unchanged
- 2026-11-16 b24: refined with Docent; statement unchanged
- 2026-11-16 b26: ambiguous-requirements-cut-pass (evidence+) attached from Orchid; find-ambiguity-by-divergent-readings created as a child from SpecFix; statement unchanged
- 2026-11-16 b31: refined with Gas Town (bound); statement unchanged
- 2026-11-16 b49: child prompt-makes-asking-expected created from Ambig-SWE; three findings and a technique attached; statement unchanged
- 2026-11-16 b52: evidence attached from Foresight-SWE; statement unchanged
- 2026-11-16 b56: refined with ClarifyCodeBench; findings attached; statement unchanged
- 2026-11-16 b57: refined with Kiro specs docs; statement unchanged
- 2026-11-16 f-b52: list-unnamed-inputs-prompt moved to surface-unstated-cases-before-done (verifier b52, log 7891): a self-check prompt, not a question raised; statement unchanged
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged; bound for unattended runs
- 2026-11-17 b75: evidence attached from revdiff; statement unchanged
- 2026-11-17 b85: refined with Pi-Remote; statement unchanged
- 2026-11-17 b100: refined with the OpenHands benchmarks repo study; statement unchanged
- 2026-11-17 b102: overlaps relation to finish-unblocked-work-before-asking (partial, from the Claude Code system-prompts archive); statement unchanged
- 2026-11-17 f-b100: OpenHands benchmarks line marked bound (verifier b100, log 14520): a harness that forbids asking is the unattended case the idea already bounds; signed-off statement unchanged
- 2026-11-17 b120: refined with the claudeflow repo study; statement unchanged
- 2026-11-17 f-b116: assure-harness open-gap line moved here from seeded-flawed-specs-with-controls (verifier b116); statement unchanged
- 2026-11-17 b125: refined with the PAHF repo study; split-tasks-by-feedback-use (technique) attached; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b125: score-question-timing-and-count (technique) attached from the ClarifyCodeBench repo study; statement unchanged
- 2026-11-17 b125: refined with the Ralph repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17316): PAHF repo line removed; the PAHF paper line already records the same ask-then-store-one-sentence step; statement unchanged
- 2026-11-17 b133: simulated-user-holds-original-spec (technique) attached from the HumanEvalComm repo study; statement unchanged
- 2026-11-18 b140: Implementations line from the VitaBench 2.0 repo study; statement unchanged
- 2026-11-18 b144: refined with the pi-subagents repo; statement unchanged
- 2026-11-18 b144: refined with the Nx repo; statement unchanged
- 2026-11-18 f-b144: nicobailon__pi-subagents line removed (verifier b144, log 19448): the earlier pi-subagents note line already holds the need_decision escalation; a paper and its own repo, or a second study of one repository, is not a second source
- 2026-11-18 c: missing-fact-value-decays demoted to finding missing-fact-value-decays, attached here (A measured result ('in one study a very late fact did worse than none'), opening 'Applied to when a missing fact arrives'; it supports raising the gap 'before acting' as ask-before-acting-when-ambiguous says.)
- 2026-11-18 c: prompt-makes-asking-expected demoted to technique prompt-makes-asking-expected, attached here (Opens 'Applied to getting the question asked': saying in the prompt 'the task may be incomplete' is a specific way to carry out 'raise the gap as one question' in ask-before-acting-when-ambiguous.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
