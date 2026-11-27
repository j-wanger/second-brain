# verification/4: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-4-evidence.md (owner answer "Yes"). Reading basis: review/codex-review/verification-4-preread-2026-11-26.json (targeted: 92 of the 469 bound items read, all 6 governing ideas, 60 findings and 26 techniques, plus two existing local research notes), and the full finding records evidence/exit-code-gate-stripped-real-repros.md and evidence/unrelated-error-flipped-reviewer.md; not all 469 items, the original studies or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. The three direct signatures stay intact until then.

## grade-by-world-evidence (signed 2026-11-16T03:46:04.773Z)
- Conflict: its statement fixes an evidence ladder with the agent's words only as a last resort; verification/4 bases a verdict on evidence that supports the particular claim, treats the account as a claim or useful lead (and sometimes the text assessed), and lets static analysis or existing applicable results prove bounded claims.
- Current (38 words): "Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort."
- Draft (37 words): "Applied to grading: the agent's words are the maker's report, a claim or lead, not proof. Judge by evidence that supports the claim, chiefly the relevant state and effects; a command run does not prove its effect."
- Display name: kept.
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## records-out-of-the-agents-reach (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement trusts only records written beyond the agent's reach; verification/4 protects the authoritative record used to judge the agent while agent-editable work and notes stay inspectable as attributed data, and requires no new logging system.
- Current (40 words): "Applied to records that grading or audit read: trust only those written where the agent cannot reach. Agents asked, prompted by a skill or rewarded readily delete or fake traces they can write; signed logs cannot show nothing was omitted."
- Draft (39 words): "Applied to records grading or audit rely on: protect the authoritative record from alteration by the assessed agent and its workers. Agents readily deleted or faked traces they could write; their notes stay inspectable attributed data, not independent proof."
- Display name: "Keep the records grading relies on outside the agent's control" (slug kept; current "Trust only records the agent cannot reach").
- Path: direct edit with History at the theme closeout.

## run-the-change-to-verify (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says to spend extra verification running the change on real input; verification/4 uses execution evidence where needed, lets static analysis, tests and simulations support appropriate claims, and requires no production run or unsafe action merely to verify.
- Current (39 words): "Reading a change cannot show how it behaves when run. Where the change runs in the product, spend extra verification on running it on real input; static review may cover files the product never runs (CI config, scripts, tests)."
- Draft (37 words): "Reading a change cannot show all of how it behaves when run. Where behaviour matters, use execution evidence suited to the claim, without an unsafe or production run merely to verify; static checks still prove bounded claims."
- Display name: "Use execution evidence where behaviour must be shown" (slug kept; current "Verify a change by running it, not by reading it again").
- Path: direct edit with History at the theme closeout.

## grader-surfaces-uncertainty (signed 2026-11-16T03:54:19.852Z)
- Conflict: its statement says an unknown never cancels an earlier fail and a broken setup fails loudly; verification/4 keeps that an unknown cannot erase an established failure but lets valid new evidence that addresses it resolve it with the history kept, and reports a broken check as a checker fault, not automatically as the product's fail.
- Current (37 words): "When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken setup fails loudly instead of silently falling back."
- Draft (39 words): "When a grader's evidence does not settle a case, it says unclear instead of forcing pass or fail. An unknown never erases an established failure, though valid new evidence can resolve it; a broken setup is reported as such."
- Display name: kept.
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## quote-bound-judgment (signed 2026-11-16T03:54:33.446Z)
- Conflict: its statement makes code confirming that each citation exists and is admissible the check; verification/4 says a resolving reference or existing quote does not establish its meaning or support, allows accurate paraphrase, and uses a suitable method where code cannot assess meaning.
- Current (35 words): "Applied to a model judge: it cites evidence with each claim (verbatim quotes or evidence IDs), code confirms each citation exists and is admissible, and verdicts code can compute (such as ordering) come from code."
- Draft (36 words): "Applied to a model judge: it cites evidence with each claim, with a usable path to the source. Code can confirm a citation resolves or a quote exists; whether it supports the conclusion still needs checking."
- Display name: "A model's verdict cites evidence whose support is checked" (slug kept; current ""A model's verdict must cite its evidence, checked by code"").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## vary-what-should-not-matter-to-a-judge (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says swap order, hide authorship and trust only verdicts that hold; verification/4 probes irrelevant cues in proportion to the risk, keeps information that genuinely matters, does not rerun every verdict in every arrangement, and says stability does not prove correctness.
- Current (40 words): "A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean to accept or reject. Swap order, hide or shuffle authorship, and trust only verdicts that hold."
- Draft (37 words): "A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean. Probe them in proportion to risk; a stable verdict is not thereby correct."
- Display name: kept.
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- grade-by-world-evidence's io.output (pass, fail or unclear) and its relations to select-changes-with-the-deployed-agent and grader-surfaces-uncertainty; records-out-of-the-agents-reach's relations; run-the-change-to-verify's relation to union-of-checkers-catches-more; vary-what-should-not-matter-to-a-judge's relations; and the incoming relations listed in the reading (including guard-fails-closed and check-the-scoring-instrument, whose own subjects are a guard and scoring code) are descriptive and compatible.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| grade-by-world-evidence | io.operation | check external side effects first, then command strings, then phrase matching as a last fallback | check the relevant state and effects, using commands run and the agent's words as leads, not proof |
| run-the-change-to-verify | relation why (to grade-by-world-evidence) | this one says a reader of code cannot see runtime behaviour at all | this one says reading code alone cannot show all runtime behaviour |
| grader-surfaces-uncertainty | relation why (to guard-fails-closed) | a broken setup must fail loudly, not fall back to a pass | a broken setup must be surfaced loudly, not fall back to a pass |
| grader-surfaces-uncertainty | relation why (to check-the-scoring-instrument) | a broken setup must fail loudly, not fall back; differs: that one covers | a broken setup must be surfaced loudly, not fall back; differs: that one covers |
| quote-bound-judgment | relation why (to deterministic-baseline-first) | code verifies the quotes and computes ordering verdicts; the model only finds evidence | code confirms citations resolve and computes ordering verdicts; whether evidence supports the conclusion is still checked |

## Bundle refreshes at the closeout
- None: no agreed decision bundle includes these ideas.
