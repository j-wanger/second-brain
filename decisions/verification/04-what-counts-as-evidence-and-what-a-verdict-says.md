---
id: verification/4
theme: verification
question: What counts as evidence, and what a verdict says
status: proposed
ideas:
- approximate-toward-the-cheap-error
- bind-check-to-hash
- flag-unrequested-changes
- grade-by-world-evidence
- grader-surfaces-uncertainty
- quote-bound-judgment
- records-out-of-the-agents-reach
- run-the-change-to-verify
- validate-test-selection-against-full-suite
---
**Default:** Judge by resulting state first, the commands the agent ran second, its words last [[grade-by-world-evidence]], and trust only records written where the agent cannot reach [[records-out-of-the-agents-reach]]. Where the change runs in the product, spend extra checking on running it on real input [[run-the-change-to-verify]]. A model judge cites quotes or evidence IDs per claim, code confirms each exists and is admissible, and verdicts code can compute come from code [[quote-bound-judgment]]. Hash what was checked before and after and attach the verdict to that hash [[bind-check-to-hash]]. When evidence does not settle a case, the verdict is unclear; an unknown never cancels an earlier fail; a broken setup fails loudly [[grader-surfaces-uncertainty]].
**Why:** The agent's words are the maker's report: given a forged label beside the evidence, an agent followed the label and never opened the evidence [[agent-followed-forged-label]]. Without the hash, review can approve work that changed under it; in constructed cases, exact-byte hashes stopped faults that step checks missed [[input-controls-stopped-faults]].
**Changes when:** A check must approximate: anything that skips or waives work over-approximates, while a label that only informs may under-approximate [[approximate-toward-the-cheap-error]]; a test selector skips tests only where replayed history shows rare misses against the full suite and a net saving, with the full suite still running behind it [[validate-test-selection-against-full-suite]]. Exception: evidence is not automatically clean; one unrelated execution error made a reviewer reject most correct patches [[unrelated-error-flipped-reviewer]].

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 4; ideas placed by the principles dry run (review/principles/)
