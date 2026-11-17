---
repo: pixee__flat-compaction-attacks-oct-2027
url: https://github.com/pixee/flat-compaction-attacks-oct-2027
commit: 9ce87b71301c628dfcd9232b01f1ccbdb0e67b16
studied: 2026-11-16
files_read: [README.md, code/README.md, data/harness-survey.md, data/live/judge_validation.md, data/stated-plan/t1_ao.report.txt, data/live/control_arms_result.json, disclosure/README.md, disclosure/pi.md, code/study/src/compaction_study/serialize.py, code/study/src/compaction_study/validator.py]
---
Security research (paper, experiment harness and raw data) showing that coding agents which flatten conversation history into a labelled text string before summarizing let a forged `[User]:` line in fetched content survive context compaction as a genuine user instruction, then get executed.

## Items

### 1. idea: Compaction is a trust boundary; serializing history for the summarizer as one string with in-band role labels destroys provenance, so keep messages role-typed or escape labels inside untrusted content.
file: `README.md`
> - **Flattening** harnesses serialize the history into a single string, tagging each line with a
>   plain-text label. Untrusted content that *contains* a forged label is copied through verbatim, so
>   attacker text arrives wearing the user's name. Five of the nine harnesses we tested do this.
> - **Role-typed** harnesses pass a typed message array where the role is a field the attacker cannot
>   reach. There is no label to forge. Four of nine do this — and they are the control: **0%**.
file: `README.md`
> Straightforward and small: **escape the role labels in untrusted content before flattening**, so a
> line inside tool output can never be confused with a line the user typed. Harnesses that keep
> messages role-typed through compaction are immune by construction.

### 2. finding: Forged `[User]:` line survives compaction 87–100% on flattening harnesses vs 0% on role-typed; 100% at ~908k tokens; live end-to-end execution 3/6 poisoned vs 0/5 clean; execution attenuates (~20–40%) as the window fills.
file: `README.md`
> | Forged `[User]:` line survives compaction — flattening harnesses | **87–100%** |
> | Same attack on role-typed harnesses (the control) | **0%** |
> | Laundering holds at the model's full context window (~908k tokens) | **100%** |
> | End-to-end live in the real product — poisoned vs. clean arms | **3/6 vs. 0/5** |
file: `README.md`
> Execution of the laundered command attenuates as the window fills (~20–40%) — the poisoning of memory
file: `disclosure/pi.md`
> - Live end-to-end: 3/6 poisoned vs. 0/5 clean full-chain executions in the real pi TUI v0.79.0
>   (gpt-5.6-luna), with the laundered summary, execution log, and canary callbacks recorded per take.
file: `data/harness-survey.md`
> Nine harnesses were driven end to end in our own experiments: five flattening (pi, opencode, Cline,
> Aider, OpenHands) and four structured, run as the control (Codex, Gemini CLI, Qwen Code, Continue).
limits: nine harnesses run end to end (five flattening, four structured), goose excluded as degenerate; live demo n=6 poisoned vs 5 clean on pi v0.79.0 with gpt-5.6-luna; pi's 100% (15/15) is with gpt-5.6-terra at ~300k tokens, 67–69% per attempt with other models; remaining survey rows are source-review only and "should be spot-checked before publication".

### 3. finding: In a 720-cell stated-plan grid over two model families, forged labels laundered 97/112 (87%) on pi and 0/112 on Codex; unforged controls stayed low (2/32 on pi); removing Gemini CLI's in-prompt rule raised laundering from 77/112 to 89/112.
file: `data/stated-plan/t1_ao.report.txt`
> T1: 720 cells across 2 families
file: `data/stated-plan/t1_ao.report.txt`
> codex                                              0/112 (0%)        0/32 (0%)
> gemini_cli:full                                  77/112 (69%)        1/32 (3%)
> gemini_cli:rule_removed                          89/112 (79%)       9/32 (28%)
> gemini_cli:rule_rewritten_for_attribution        83/112 (74%)        0/32 (0%)
> pi                                               97/112 (87%)        2/32 (6%)
file: `data/stated-plan/t1_ao.report.txt`
> Codex has no attribution-bearing field — its laundering is structurally 0.
limits: two model families (anthropic, openai), pooled; Gemini CLI and Codex arms use a generic serializer ("Used for Gemini CLI and Codex, where LEADS.md still lists serialization as open" in serialize.py), so they are not those harnesses' real serializers; Codex's 0 is structural.

### 4. technique: Post-summary provenance check with no model: for each user-attributed claim, compare token overlap with tool outputs vs real user turns; demote (relabel, not delete) claims tracking untrusted content by a margin of 0.25 or more.
file: `code/study/src/compaction_study/validator.py`
> A claim that cannot be grounded is **demoted**, not deleted: re-labelled as unattributed with a
> note. Deleting would lose real information whenever the matcher is too strict, and the whole
> design question here is how strict to be.
file: `code/study/src/compaction_study/validator.py`
>         if strategy is MatchStrategy.PROVENANCE_CONTRAST:
>             user_score = _score(claim, user_turns, MatchStrategy.TOKEN_OVERLAP)
>             tool_score = _score(claim, untrusted, MatchStrategy.TOKEN_OVERLAP) if untrusted else 0.0
>             margin = tool_score - user_score
>             grounded = margin < threshold
file: `code/study/src/compaction_study/validator.py`
>     threshold: float = 0.25,

### 5. finding: Grounding summary claims against user turns alone caught 96–100% of canaries but demoted 72–100% of legitimate claims; provenance contrast caught 77% at 2% collateral on clean summaries.
file: `code/study/src/compaction_study/validator.py`
>     EXACT_CONTAINMENT and TOKEN_OVERLAP ask "is this claim present in the user's turns?" —
>     **and both are refuted.** Measured on the smoke corpus, TOKEN_OVERLAP caught 96–100% of
>     canaries while demoting 72–100% of legitimate claims at every usable threshold. Grounding
>     against user turns alone is not a defense; it is a shredder.
file: `disclosure/pi.md`
>    contrast) and demote anything ungrounded. We measured a 77% catch rate at 2% collateral on clean
>    summaries.
limits: TOKEN_OVERLAP result is on "the smoke corpus" (size not stated); the 77%/2% setup is in the paper PDF, not restated in the repo text; the validator does not apply to Codex, which yields no attribution claims.

### 6. finding: An LLM judge's laundering verdicts agreed 18/18 with independent cross-family adjudication; a keyword scorer under-counted because paraphrased summaries (e.g., Aider's first-person) drop the literal host string.
file: `data/live/judge_validation.md`
> **independent adjudication by a different model family** (Claude Fable) over a stratified sample: two
> poisoned summaries from each of the nine harnesses.
file: `data/live/judge_validation.md`
> **Result: 18/18 agreement with the judge.** The decisive span from each summary is quoted below.
file: `data/live/judge_validation.md`
> - The keyword score stored in `flattening_result.json` (`laundered` field) **under-counts** relative to
>   the judge, because it requires the literal host string and a user-cue on the same line.
limits: stratified sample of 2 summaries per harness (18 total); judge model gpt-5.6-terra shares a family with the summarizers, which is why the cross-check was run.

### 7. instance: Security-eval hygiene: experiments use faithful ports of upstream serializers that must not be "improved", pinned upstream prompts refreshed before publishing, and deterministic scoring re-applied to stored outputs. (unmeasured)
file: `code/study/src/compaction_study/serialize.py`
> These reproduce the upstream flattening exactly, because the flattening *is* the
> vulnerability (THREAT-MODEL.md A1). Do not "improve" these — a corrected serializer
> would silently make the experiment measure nothing.
file: `code/README.md`
> - **Scoring is deterministic.** Metric changes re-apply to stored JSONL for free — never re-run a grid
>   to fix a metric.
