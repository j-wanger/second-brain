---
name: A lesson written from a correction states the class, not the case
aliases: [rule not exception]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: fix-the-class-at-a-shared-point, type: overlaps, why: "shared: handle the class once instead of each case; differs: this is about the text of a learned lesson or rule, not a code fix at a shared point"}
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: a lesson is written in general form (routines with placeholders), not as the concrete case; differs: here the lesson comes from a correction and the failure is an exception list"}
  - {to: holdout-matches-the-claim, type: supports, why: "an exception list passes practice and fails unseen siblings, so only a held-out sibling shows whether the class was learned"}
---
When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory can append each correction as an exception, which passes practice but fails unseen siblings.

## Implementations
- notes/items/arxiv-org-abs-2610-40758.md: CLR-Bench asks whether self-evolving state learns the hidden rule behind feedback or appends each correction as an exception; tasks let an exception list pass practice, but only the rule passes the test
- sources/repos/BoundaryML__baml.md: agent-built SDKs needed hand-written docs stating the recursive correctness rules, since no finite set of test cases steered agents to a recursively correct implementation (unmeasured)
- sources/repos/CapeOfGoodCode__prepush-ci.md: a coach loop may propose a rule change only from the same kind of signal seen at least twice, citing it: a pattern, not a case (unmeasured)
- sources/repos/KangsanKim07__MemoryTransferLearning.md: the authors conclude that high-level insights generalize across domains while low-level traces anchor the agent on the wrong implementation (authors' reading of their results)
- sources/repos/NJU-LINK__CodeTracer.md: a background extractor every 8 steps or 30000 new tokens keeps only new reusable insights about the agent type, never task file or variable names, in a per-type file capped at 50,000 characters (unmeasured)
- sources/repos/RealLcz__MGM.md: the self-improvement prompt bans hard-coded repo, file or library names and task-derived keyword tables and copying the donor's diff; decisions are computed at run time (unmeasured)
- sources/repos/ZJU-CTAG__ExLabel.md: the reflection prompt requires abstract, generalizable lessons that name no functions, variables or string contents from the code (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: most auto-iterate loops fail by special-casing examples (unmeasured)
- +4 more like these: sources/repos/cmpnd-ai__skilled-proposer.md; sources/repos/fallow-rs__fallow.md; sources/repos/google-gemini__gemini-cli.md; sources/repos/nanocoai__nanoclaw.md
- sources/repos/cmpnd-ai__skilled-proposer.md: a prompt optimizer's stock proposer copies entities, numbers and answers from training traces into the instruction; for code proposals it can write a branch that returns one training answer (unmeasured)
- sources/repos/fallow-rs__fallow.md: an end-of-task sweep keeps a lesson only if it stays true after paths, versions and counts change and changes a future decision, stored as a type, check or script before text (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: to fix a failing eval, change tool descriptions or the system prompt with a broad engineering principle, not a forbidden-syntax list; making the test prompt easier is a last resort (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: the agent-editable memory definition says to remember the approach, not the instance, asking what a worth-keeping case is an instance of (unmeasured)

## History
- 2026-11-16 b62: created from CLR-Bench (arXiv 2610.40758); fix-the-class-at-a-shared-point covers code fixes, not the text of learned lessons
- 2026-11-16 f-b62: overlaps relation to induce-routines-from-successes; abstract-over-concrete-memory attached as evidence+ and stronger-model-learned-from-feedback-alone as evidence-; second sentence changed from 'tends to' to 'can', since on the stronger model the methods learned the rule from feedback alone (verifier b62, logs 9530, 9539)
- 2026-11-17 b90: refined with the BAML repo; statement unchanged
- 2026-11-17 b90: refined with the prepush-ci repo; statement unchanged
- 2026-11-17 b97: refined with the Memory Transfer Learning code repo; statement unchanged
- 2026-11-17 b99: refined with the CodeTracer repo study; statement unchanged
- 2026-11-17 b103: refined with the MGM repo study; statement unchanged
- 2026-11-17 b109: refined with the ExLabel repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the oncall-kit repo; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; statement unchanged
- 2026-11-17 f-b114: oncall-kit line moved to fix-the-class-at-a-shared-point (verifier b114, log 16018): amending the shared playbook a repeated miss came from says nothing about whether a lesson's text states the class; statement unchanged
- 2026-11-17 m-b115: merge repair: the oncall-kit line f-b114 moved to fix-the-class-at-a-shared-point, restored by the union merge, removed again; statement unchanged
- 2026-11-17 m-b115: merge repair: removing the restored oncall-kit line brought the b117 BMAD-METHOD line into the counted first 8 (274 words, cap 250); that same-round line cut to its claim about lessons; statement unchanged
- 2026-11-17 b119: refined with the skilled-proposer repo study; statement unchanged
- 2026-11-17 f-m-b115: BMAD-METHOD line restored to the source's sense, the failure that ends most loops (special-casing the failing input) rather than what loops mostly do (verifier m-b115, log 16644); the b117 wording could not be restored verbatim without overrunning the 250-word cap, left for the owner; the dropped guards moved to self-correction-needs-external-signal; statement unchanged
- 2026-11-17 m-b119: merge repair: the m-b115 BMAD-METHOD wording the union merge restored removed; the f-m-b115 version stays; statement unchanged
- 2026-11-17 m-b119: merge repair: removing the restored m-b115 BMAD-METHOD line brought the b119 skilled-proposer line into the counted first 8 (272 words, cap 250); that same-round line moved after the BMAD line, uncounted as the b119 lane left it, wording unchanged; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b129: refined with the Gemini CLI repo study; statement unchanged
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-18 c: rule-scope-names-where-not-to-fire demoted to technique rule-scope-names-where-not-to-fire, attached here ("Applied to a learned rule's scope": stating "where it must not fire" refines how the class in lesson-states-the-class-not-the-case is written.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
