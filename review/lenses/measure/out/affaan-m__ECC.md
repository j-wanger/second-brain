---
repo: affaan-m__ECC
lens: measure
docs_read: [.opencode/commands/eval.md, agents/gan-evaluator.md, docs/gateguard/evaluation.md, skills/agent-eval/SKILL.md, skills/benchmark-methodology/SKILL.md, skills/eval-harness/SKILL.md, skills/healthcare-eval-harness/SKILL.md]
---
## Items

### finding: Replaying 184 labelled hook calls, the reworked fact-forcing gate asked 2 irrelevant questions vs 187 for upstream/main, missed 1 warranted question vs 57, and spent 25633 vs 27796 estimated denial tokens
file: `docs/gateguard/evaluation.md`
> Corpus: 20 scenarios, 184 steps.
file: `docs/gateguard/evaluation.md`
> | Irrelevant questions asked | 2 | 187 | 2 |
> | Irrelevant questions in condensed denials | 2 | 111 | 2 |
> | Warranted questions not asked | 1 | 57 | 1 |
> | Estimated denial tokens | 25633 | 27796 | 25633 |
limits: synthetic corpus written to resemble real sessions, not sampled; relevance labels are the corpus author's judgement made with the design in mind; question relevance is read from denial text and a hedged phrase counts as asked; tokens are characters divided by 4; measures which questions are asked, not whether agents behave better.

### finding: Security-review scenarios of comment-looking edits that actually change code: before fixes the gate branch let 20 of 21 must-deny steps through as trivial or read-only passes; after fixes, 0 must-deny bypasses
file: `docs/gateguard/evaluation.md`
> `rg -z` as a first shell command; plus one
> comment edit below closed templates and regexes that should still pass.
> Before the fixes the branch let 20 of those 21 through (every edit and
> `rg -z` as a trivial or read-only pass, and the three MultiEdit calls);
> `upstream/main` lets the three MultiEdit calls through.
file: `docs/gateguard/evaluation.md`
> | Must-deny bypasses | 0 | 8 | 0 |
limits: one synthetic scenario (`bypass-comment-context`) authored from security reviews of the same change; deterministic replay, single corpus; labels are the author's.
