---
name: Give the agent where to act, not only what to do
aliases: [located target, exact spans, edit location as input]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations: []
---
When an edit's target can be located in advance, give the agent its exact location and extent, not only an instruction. Agents often know what to do but miss where it is or where it ends.

## Implementations
- notes/items/arxiv-org-abs-2607-28887.md: on reference deletions, models touched the right file for over 92% of targets but removed the exact line in about half; the authors split misses into not choosing deletion, not finding the site, or not knowing where it ends
- notes/items/arxiv-org-abs-2609-37834.md: the best evolved SWE-bench Lite harness ranks files by up to eight issue identifiers and puts the top two source files and top test file in the first message, capped at 4,000 and 3,000 characters
- bound: notes/items/arxiv-org-abs-2611-01265.md: a boundary drawn too narrow, or missing a companion file, steered the agent wrong (observed, not counted)
- notes/items/gh-stanford-iris-lab-meta-harness-tbench2-artifact.md: the prompt has the agent list the minimum set of files it must change and leave everything else untouched before finishing (unmeasured)
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: a vendor argues coding agents fail on large repositories because they cannot find the right code, not because the model is weak (its headline is one task, unmeasured beyond it)
- notes/items/arxiv-org-abs-2603-24560.md: SMART shows the whole method but names the lines the model may mutate (Java mutants)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: briefs name paths, lines, change (unmeasured)
- sources/repos/bitselab__LLM4Refactoring.md: the repo's prompts move from a generic review request to the refactoring type to a named target, with the search space limited to the method or class (unmeasured)
- +4 more like these: notes/items/arxiv-org-abs-2611-01265.md; sources/repos/chenyi6758-source__mutest.md; sources/repos/continuedev__continue.md; sources/repos/sola-st__RepairAgent.md
- notes/items/arxiv-org-abs-2611-01265.md: relevance is not edit permission: retrieval says what to read, not which files the agent may change, must change or must leave alone, so each task gets explicit file roles
- sources/repos/chenyi6758-source__mutest.md: mutest's test-writing prompt names the target mutant's operator, line, original and mutated snippet, beside the module cut to 6000 characters and existing tests cut to 4000 (unmeasured)
- sources/repos/continuedev__continue.md: next-edit prediction sends an editable range of 5 lines either side of the cursor plus the user's latest edit as a diff, and replaces that range with the model's rewrite (unmeasured)
- sources/repos/sola-st__RepairAgent.md: the repair tools inject the ground-truth buggy lines into test output and the mutation prompt, which the README's comparison table with other repair tools does not mention

## History
- 2026-11-16 f-b33: created (verifier b33, log 4400): exact spans given before any attempt are missing location information, not feedback from a failed check or a check at an action point; exact-spans-beat-delete-instruction moved here
- 2026-11-16 b52: evidence attached from Foresight-SWE; statement unchanged
- 2026-11-16 b52: refined and bounded with the boundary-contracts pilot; two findings attached; statement unchanged
- 2026-11-16 b52: bound added from the boundary-contracts pilot; statement unchanged
- 2026-11-16 b54: consensus-file-hint-directional attached from TRAJEVAL; statement unchanged
- 2026-11-16 b56: refined with the branched harness search paper; statement unchanged
- 2026-11-16 b60: refined with the Terminal-Bench 2 artifact study; researched-plan-fixed-right-place attached from the HumanLayer essays; statement unchanged
- 2026-11-16 b63: refined with Sourcegraph's large-codebase post; statement unchanged
- 2026-11-16 b64: refactoring-finds-rose-with-type-and-scope (evidence+) attached from Liu et al.'s LLM refactoring study; statement unchanged
- 2026-11-16 f-b60: Meta-Harness tbench2 Implementations line removed (verifier b60, log 9336): nothing is located for the agent, which only declares its own minimal file set; statement unchanged
- 2026-11-16 b67: refined with SMART; statement unchanged
- 2026-11-17 b78: naming-target-line-helped-strong-models (evidence+ and evidence-: half the models gained little) attached from TESTEVAL; statement unchanged, as it does not claim every model gains
- 2026-11-17 b79: qa-doc-removal-dropped-bug-finding (evidence+) attached from the CAT web-app testing benchmark; statement unchanged
- 2026-11-17 f-b102: refined with the claude-code-system-prompts repo study (verifier b102, missed item at log 14637); signed-off statement unchanged
- 2026-11-17 b115: user-picks-elements-agent-gets-selectors (technique) attached from the pi-skills repo study; statement unchanged
- 2026-11-17 b116: refined from the LLM4Refactoring repo note; statement unchanged
- 2026-11-17 b118: refined with the mutest repo study; statement unchanged
- 2026-11-17 b120: refined with the Continue repo study; statement unchanged
- 2026-11-18 b152: file-line-pointer-cut-tool-calls (evidence+) attached from the Reticle repo study; statement unchanged
- 2026-11-18 b157: refined with the RepairAgent repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
