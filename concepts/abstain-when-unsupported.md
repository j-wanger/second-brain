---
name: Say it is missing instead of inventing it
aliases: [abstention, premise awareness]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
  - {hub: stale-or-conflicting-facts, role: also}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: say it is unknown rather than invent; differs: that one is the grader"}
---
When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.

## Implementations
- bound: notes/items/arxiv-org-abs-2608-29460.md: on well-specified tasks an escalation exit may become a way of giving up; score it on the held-out outcome, not the escalation rate (inferred, untested)
- sources/repos/multi-agent-systems-failure-taxonomy__MAST.md: a MAST example: a proxy agent kept repeating instructions to an assistant that lacked information, where it should have supplied it or said it did not have it and ended the interaction (the case to avoid)
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores abstention on false-premise questions as a separate ability
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder note: when a reproduction test does not fail on the base code, the tester says so instead of inventing advice (adaptation, unmeasured)
- notes/items/arxiv-org-abs-2503-18813.md: CaMeL's quarantined parser sets have_enough_information=false rather than guess, which raises an error so a missing value fails loudly
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard checks a task for a test-description conflict before any agent works on it, because agents given such tasks rarely report it and instead edit tests or hard-code outputs (cited from ImpossibleBench)
- sources/repos/AlexITC__expense-tracker.md: the expense tracker's agent instructions require a parser that cannot determine a required value to fail loudly rather than store a guessed default (unmeasured)
- sources/repos/AlexITC__portfolio.md: a personal site's prompt pointing a model at its llms.txt resume tells it to say plainly when something is not evidenced in the file rather than guess (unmeasured)
- +15 more like these: sources/repos/DeusData__codebase-memory-mcp.md; sources/repos/MicTx__spec-harness.md; sources/repos/OpenHands__extensions.md; sources/repos/aerovato__operator-memory.md; sources/repos/astral-sh__uv.md; sources/repos/automazeio__ccpm.md; sources/repos/dangtruong01__swe-cc-arxiv.md; sources/repos/fallow-rs__fallow.md; sources/repos/github__spec-kit.md; sources/repos/githubnext__gh-cao.md; sources/repos/google-research__camel-prompt-injection.md; sources/repos/google__gvisor.md; sources/repos/itsallcode__openfasttrace.md; sources/repos/jsdom__jsdom.md; sources/repos/prmbiy__specguard.md
- sources/repos/DeusData__codebase-memory-mcp.md: a child agent without tool access gets the parent's evidence as data and, if it is short, returns the exact query the parent should run instead of guessing (unmeasured)
- sources/repos/MicTx__spec-harness.md: volatile external facts from model memory are marked for retrieval with source and dates, or stay UNVERIFIED-EXTERNAL rather than carry an invented date (unmeasured)
- sources/repos/OpenHands__extensions.md: without a fetch tool a citation skill must answer that no official source was found rather than cite URLs from memory it cannot verify (unmeasured)
- sources/repos/aerovato__operator-memory.md: a setup interview always offers Skip and leaves a skipped topic unfilled rather than inferring an answer or default; it asks only questions whose answers change the result (unmeasured)
- sources/repos/astral-sh__uv.md: reproduction prompts forbid inferring that a bug reproduces from reading source or a related issue, and require observed behaviour kept apart from hypotheses and no unconfirmed root cause (unmeasured)
- sources/repos/automazeio__ccpm.md: the changelog says context-generating commands gained self-verification checkpoints and an explicit 'Assumption - requires verification' flag for unverified claims (unmeasured)
- sources/repos/dangtruong01__swe-cc-arxiv.md: a rule-extraction agent must fetch every page it assesses, never judge from navigation titles or prior knowledge, and mark a failed fetch rather than assert a file's contents (unmeasured)
- sources/repos/fallow-rs__fallow.md: the shipped agent skill says abstain when evidence is incomplete: an empty result is conclusive only with a complete status, and partial results are never deletion proof (unmeasured)
- sources/repos/github__spec-kit.md: Spec Kit's spec template makes the model write a NEEDS CLARIFICATION marker for an unstated choice, such as the login method, instead of a plausible guess (unmeasured)
- sources/repos/githubnext__gh-cao.md: a workflow-smell catalogue names hallucination pressure: instructions that demand an answer when tools or evidence are unavailable instead of permitting missing-data or noop outcomes (unmeasured)
- sources/repos/google-research__camel-prompt-injection.md: CaMeL's quarantined model is told wrong data cannot be detected downstream, so it sets have_enough_information to false rather than guess (unmeasured)
- sources/repos/google__gvisor.md: gVisor's desktop agent instructions require naming the on-screen label an answer was read from and forbid filling a plausible answer from memory (unmeasured)
- sources/repos/itsallcode__openfasttrace.md: a reverse-spec skill records a code-versus-docs contradiction for the user to decide and must not invent coverage the code lacks, listing it as an open issue (unmeasured)
- sources/repos/jsdom__jsdom.md: jsdom's AGENTS.md forbids inventing test results or citations, and says to stop and ask the human when the environment prevents required tests or no test can be made to fail (unmeasured)
- sources/repos/prmbiy__specguard.md: the repo README frames the tool as catching a broken objective before an agent or training run learns to cheat on it, since agents rarely report a test-description conflict (unmeasured here, cited)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: relation added to ask-before-acting-when-ambiguous (partial overlap)
- 2026-11-15 b2: overlap added to grader-surfaces-uncertainty
- 2026-11-15 b2: refined with STALE; added that recognising a change does not carry over to rejecting a false premise
- 2026-11-15 s1: overlaps turned into parent of ask-before-acting-when-ambiguous; project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub missing-information, also stale-or-conflicting-facts
- 2026-11-16 b50: refined with MemCoder; statement unchanged
- 2026-11-16 b52: escalation-tool-fixed-receipt and escalation-and-policy-cut-test-hacking attached, bound added, from the escalation-channel paper; statement unchanged
- 2026-11-16 f-b50: MemCoder line removed; repro-test-base-then-patch (technique) attached instead (verifier b50, log 7532); statement unchanged
- 2026-11-17 b71: refined with CaMeL; statement unchanged
- 2026-11-17 b75: refined with SpecGuard; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b87: refined with the portfolio repo note; statement unchanged
- 2026-11-17 b91: Implementations line from codebase-memory-mcp
- 2026-11-17 b99: refined with the spec-harness repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands evidence-based-citations skill; statement unchanged
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 b115: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b116: abstain-sentinel-scored-on-unanswerable (technique) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b121: Implementations line from the SWE-CC repo study; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-17 b128: refined with the Spec Kit repo study; statement unchanged
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-17 b129: refined with the CaMeL repo study; statement unchanged
- 2026-11-17 b129: refined with the gVisor repo study; statement unchanged
- 2026-11-17 b132: premise-check-needs-current-support and fallback-retrieval-cannot-authorize (techniques) attached from the STALE repository; statement unchanged
- 2026-11-17 b132: loaded-artifact-weakened-premise-resistance (evidence+) attached from the dokimi repository; statement unchanged
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-17 b134: refined with the jsdom repo study; statement unchanged
- 2026-11-18 f-b132: STALE paper line (CUPMem premise check) moved to the technique premise-check-needs-current-support's Sources, so one item has one outcome (verifier b132, log 18213)
- 2026-11-18 b143: refined with the MAST repo study; statement unchanged
- 2026-11-18 b149: abstention-by-trace-regex-scored-on-failure (technique) attached from the HAL harness repo study; statement unchanged
- 2026-11-18 b149: refined with the SpecGuard repo study; statement unchanged
- 2026-11-18 b154: Implementations line from the Proven repo study; statement unchanged
- 2026-11-18 f-b149: verifier b149 (log 19980): the SpecGuard paper note already holds the same framing; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; prmbiy__specguard line removed; statement unchanged
- 2026-11-18 f-b154: verifier b154 (log 20453): the same repository's same recall-for-precision trade is already recorded on obligations-before-prohibitions (notes/items/gh-saphan-ai-proven.md: 'a reviewer that reports only proven findings trades recall for precision'); abstain-when-unsupported is about saying information is missing, which silently leaving a bug out is not; saphan-ai__proven line removed; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: hold-answer-cut-wrong-repairs (evidence+) attached from gbrain; statement unchanged
