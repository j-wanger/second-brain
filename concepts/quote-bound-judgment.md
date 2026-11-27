---
name: "A model's verdict cites evidence whose support is checked"
aliases: [quote binding, verbatim evidence check, admissible evidence IDs]
kind: pattern
parent: derived-knowledge-checkable-against-origin
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: code confirms citations resolve and computes ordering verdicts; whether evidence supports the conclusion is still checked}
---
Applied to a model judge: it cites evidence with each claim, with a usable path to the source. Code can confirm a citation resolves or a quote exists; whether it supports the conclusion still needs checking.

## Implementations
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce validate_facts rejects a judgment whose quotes are not in the cited event; resolve computes "statement before first action" from event sequence numbers
- notes/items/arxiv-org-abs-2603-03800.md: a model labels 24 trace features through a forced tool call with a quote per feature; no code check of quotes is described
- notes/items/arxiv-org-abs-2607-03100.md: fail and warning verdicts must cite evidence_refs paths, and a resolver in code downgrades any that do not resolve; resolving checks form only
- notes/items/arxiv-org-abs-2607-03100.md: against an earlier pipeline differing in several parts, fail precision rose 23.5% to 41.4% and recall fell 72.7% to 38.7% (descriptive, context only)
- notes/items/gh-umputun-revmux.md: revmux overwrites finding ids and sources in code; synthesis must cite merged ids, and an unknown or double-claimed id is a hard error (unmeasured)
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix's reviewer, blind to repairs, must cite the task text or a repo line for every blocking finding, and the host checks the citations; an uncited finding is only a suggestion
- notes/items/neurips-cc-virtual-2026-172912.md: check results fed into a judge prompt may anchor it on green, so they are stated as fixed facts and the judge is pointed at what checks cannot read (untested inference)
- +8 more like these: notes/items/arxiv-org-abs-2609-11028.md (labels, not verdicts); notes/items/gh-meridianlabs-ai-inspect-scout.md, notes/items/gh-metr-inspect-agents.md; notes/items/gh-transluceai-docent.md (unfound spans cut); notes/items/gh-saphan-ai-proven.md; notes/items/gh-google-research-harness2.md; notes/items/arxiv-org-abs-2606-07682.md (unfound quotes rejected); notes/items/arxiv-org-abs-2610-07757.md (quotes grounded)
- notes/items/arxiv-org-abs-2607-26819.md: RepoComplianceBench runs a mechanical pass first, then an LLM judge with per-rule rubrics whose answers cite trajectory evidence and fail closed
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench gives the judge a per-checkpoint evidence pack; it may cite only admissible evidence IDs, and code gates admissibility, ordering and completeness
- notes/items/arxiv-org-abs-2608-18167.md: proposed by the note: a must-fix finding stands unless the rebuttal cites code or a test run that refutes it, so a confident uncited rebuttal cannot make a reviewer drop a real bug (unmeasured)
- notes/items/gh-google-elephant-goldfish-model.md: an author contesting a review finding must cite a file the reviewer could read; counter-evidence outside those files goes to the human (unmeasured)
- sources/repos/NJU-LINK__CodeTracer.md: code checks a trajectory judge's output against the source: every labelled step id must exist, required keys be present and reward signals lie in [-1.0, 1.0] (unmeasured)
- sources/repos/OpenHands__extensions.md: before posting, a review agent re-reads the file, confirms the defect on the current head and checks the line against the workspace, not diff hunk arithmetic; the agent, not code, checks (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a stop-condition judge must quote transcript text, returns not met on insufficient or possibly truncated evidence, and treats the worker's claim that a goal is impossible as evidence, not proof (unmeasured)
- sources/repos/alibaba__skill-up.md: code rejects an agent-judge verdict whose criterion has missing or empty evidence, though it does not check the evidence exists in the material (unmeasured)
- sources/repos/anthropics__claude-plugins-official.md: security verifiers may refute a finding only with a mitigation they located and read; a repository comment claiming safety is not a mitigation (unmeasured)
- sources/repos/fallow-rs__fallow.md: triage claims about cause carry a confidence level from direct to unknown, and 'because' may be written only with a file:line, commit or command output (unmeasured)
- sources/repos/kenn-io__agentsview.md: agentsview's tool-effectiveness judge must cite message ordinals that were in its prompt, code rejects any other, and it must answer unknown when evidence was cut; one correction prompt names the error (unmeasured)
- sources/repos/langchain-ai__open-swe.md: incident reports keep only claims whose evidence IDs match evidence collected this turn, record a gap for dropped ones, and mark a report with no supported headline inconclusive (unmeasured)
- sources/repos/obra__superpowers.md: session-diagnosis analysts each return a fixed finding shape, and the dispatcher discards any finding without a path:line citation (unmeasured)
- sources/repos/open-compass__AgentCompass.md: trajectory annotations must quote exact substrings of each turn's thought; code repairs whitespace or typography drift to an exact span or drops the quote (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: a premortem skill lists risks by pattern first, then flags one only after reading the surrounding code and naming which mitigation was looked for and not found (unmeasured)
- sources/repos/perplexityai__SPACE.md: a blind pairwise review prompt asks for path:line for claims and tells the judge not to reward size or thoroughness, since a smaller change can be better (unmeasured)
- sources/repos/tanjalshukla__HedwigCLI.md: a model noticer proposing preference patterns every 5 turns must cite real trace IDs; code checks them against the trace store and drops uncited candidates (unmeasured)

## History
- 2026-11-15 b3: created from TellOnce as a child of derived-knowledge-checkable-against-origin
- 2026-11-15 b3: refined with MemSecBench; widened from quotes to any checkable citation (evidence IDs) plus an admissibility gate; name changed from quote to cite
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b7: refined with TestPrism (TestHelix); statement unchanged
- 2026-11-16 b7: refined with RepoComplianceBench; statement unchanged
- 2026-11-16 b8: refined with revmux; statement unchanged
- 2026-11-16 b12: refined with the persistent constraint compliance audit; statement unchanged
- 2026-11-16 b13: refined with the rubric-supervised critic paper; statement unchanged
- 2026-11-16 b14: quote-near-cited-line (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b18: refined with BenchShield; statement unchanged
- 2026-11-16 b20: fold-then-fuzzy-quote-check (technique) and exact-match-overstates-fabrication (evidence+) attached from the token-waste paper; statement unchanged
- 2026-11-16 b22: refined with Inspect Scout and METR inspect-agents (counted line, which now also holds the BenchShield line, gloss shortened); statement unchanged
- 2026-11-16 b24: one-packet-many-lenses (technique) attached from coop; statement unchanged
- 2026-11-16 b24: refined with Docent (counted line); TestHelix and 2603-03800 glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b27: verbatim-check-on-proposed-facts and cited-events-and-vote-quorum (technique) attached from SessionFarmer; statement unchanged
- 2026-11-16 b27: script-pins-claim-graders-miss (technique) attached from the Trail of Bits mutation testing post; statement unchanged
- 2026-11-16 b27: failure-classifier-quotes-verbatim (technique) attached from TestSuiteBench; statement unchanged
- 2026-11-16 b28: refined with Proven (counted line); statement unchanged
- 2026-11-16 b28: evidence-predicate-judge (technique) attached; statement unchanged
- 2026-11-16 b30: composer-cites-trajectory-evidence (technique) attached from Harness^2; statement unchanged
- 2026-11-16 b30: point-of-use-memory-judge (technique) attached from MemUse; statement unchanged
- 2026-11-16 b31: refined with the Harness2 repo (counted line: proposer must cite a trajectory moment per change); statement unchanged
- 2026-11-16 b33: refined with SWE-Marathon (counted line; one tail gloss shortened for room); statement unchanged
- 2026-11-16 b33: refined with RepoNorm (counted line; two tail glosses cut for room); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b36: quote-locates-line (technique) attached from the ocr repo; statement unchanged
- 2026-11-16 b43: evidence attached from the Sauron verifier paper; statement unchanged
- 2026-11-16 f-fix-b43: 2607-03100 entry added as the 9th Implementations line, uncounted (verifier fix-b43, log 6880), and its descriptive pipeline comparison as a context line in place of the dropped finding grounded-judge-traded-recall-for-precision (verifier fix-b43, log 6881); statement unchanged
- 2026-11-16 f-m-b47b: lines reordered to fit the cap with every uncounted line at 30 words or fewer (verifier m-b47b; the df40e62 shortest-first reorder had no log or History line): the +8 count line moved into the first 8 so TestHelix and NeurIPS 172912 (33 words each) are counted; RepoComplianceBench and MemSecBench placed after it; text unchanged
- 2026-11-16 b64: refined with Qiu and Gill's Adversarial Review paper; uncited-critic-confirmed-fabrications (evidence+), critic-disagrees-with-citation-or-concern and uncited-disagreement-downgraded (technique) attached; statement unchanged
- 2026-11-17 b68: refined with Elephant-Goldfish Model; statement unchanged
- 2026-11-17 b72: category-questions-answered-with-cited-ranges (technique) attached from Dockerless; statement unchanged
- 2026-11-17 b95: isolated-analyst-cites-message (technique) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b99: refined with the CodeTracer repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands code-review skill; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b110: name-unverified-quotes-on-judge-retry (technique) and verbatim-copy-notes-drew-refusals (evidence-) attached from the swe-marathon repo study; statement unchanged, since evidence IDs are already allowed
- 2026-11-17 b112: refined with the skill-up repo study; statement unchanged
- 2026-11-17 b113: refined with the official Claude Code plugins repository; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b125: verdict-required-for-every-candidate (technique) attached from the fallow repo study; statement unchanged
- 2026-11-17 b126: context line from the flow-a11y repo study
- 2026-11-17 f-b126: flow-a11y repo context line removed (verifier b126, log 17498): the 2607-03100 context line already holds the same comparison with the same numbers; statement unchanged
- 2026-11-17 b134: refined with the agentsview repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study; statement unchanged
- 2026-11-18 b145: refined with the superpowers repo study; statement unchanged
- 2026-11-18 b145: refined with the AgentCompass repo study; statement unchanged
- 2026-11-18 b148: Implementations line from the Continuous-Claude-v3 repo study; statement unchanged
- 2026-11-18 b148: Implementations line from the SPACE repo study; statement unchanged
- 2026-11-18 b158: HedwigCLI citation-gate line added; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/4 (review/verification-4-metadata-2026-11-26.json): relation why (to deterministic-baseline-first)
- 2026-11-26 p: owner accepted proposal quote-bound-judgment@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-4-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
