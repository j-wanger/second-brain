---
repo: trailofbits__skills
url: https://github.com/trailofbits/skills
commit: e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .github/scripts/validate_plugin_metadata.py, plugins/code-improver/evals/README.md, plugins/goal-prompt/evals/README.md, plugins/goal-prompt/evals/check_contamination.py, plugins/yara-authoring/evals/README.md, plugins/property-based-testing/README.md, plugins/audit-context-building/README.md, plugins/rust-review/agents/rust-review-fp-judge.md, plugins/rust-review/agents/rust-review-worker.md, plugins/rust-review/skills/rust-review/SKILL.md]
---
Trail of Bits' marketplace of Claude Code / Codex plugins (skills, subagents, workflows) for security auditing and engineering, with a validator, contributor rules for agent-facing prompts, and paid with/without-plugin ablation evals per plugin.

## Items

### 1. idea: A checker that inspects zero items must fail rather than pass; give every counting or matching check a fixture proving it still detects its target.
file: `AGENTS.md`
> **A checker that inspects zero items must fail, not pass.** This is the single most
> expensive class of bug in a repo like this one, because it is invisible on every read
> and in every review. Real examples, all of which were green for months:
file: `AGENTS.md`
> - an eval grader that judged the response text rather than the artifact, so a run that
>   skipped the actual work still scored a pass

### 2. technique: The plugin validator's self-test builds known-bad fixtures and also fails if fewer than 113 assertions ran, so a truncated self-test cannot print success; the contamination checker likewise errors when there is nothing to inspect.
file: `.github/scripts/validate_plugin_metadata.py`
> # Floor for --self-test, set to the exact number of assertions the fixtures run. There is
> # no slack on purpose: dropping one has to be a deliberate edit here, not a silent loss.
> SELF_TEST_MINIMUM = 113
file: `plugins/goal-prompt/evals/check_contamination.py`
> Per house rules, the checker fails when it has nothing to inspect: a result
> with no cases, no baseline arm, or no response text is an error, not a pass.

### 3. idea: Do not tell a reviewer agent to pre-filter by severity; it finds the bugs and then silently drops them. Ask for everything with a severity and filter in a separate pass.
file: `AGENTS.md`
> - **Do not tell a reviewer to pre-filter.** "Only report high-severity issues" is
>   followed literally: the model investigates just as thoroughly, finds the bugs, and
>   then declines to report what it judges below the bar. Precision rises, recall appears
>   to collapse, and the regression looks like a capability problem when it is a prompt
>   problem. Ask for everything with a severity attached and filter in a separate pass —
>   `c-review` and `rust-review` do this correctly if you want a model to copy.

### 4. technique: rust-review passes the severity filter to worker subagents as informational only; workers file every confirmed bug, a dedup judge then an FP+severity judge run in sequence, and only report rendering applies the filter.
file: `plugins/rust-review/agents/rust-review-worker.md`
> 4. **Do NOT apply `severity_filter` to gate findings.** That field is in your spawn prompt for context only; it governs which findings appear in the final `REPORT.md`, not which findings exist on disk.
file: `plugins/rust-review/agents/rust-review-fp-judge.md`
> You are a senior security auditor. This judge runs **second** in the pipeline — after dedup has already merged duplicates. You operate on **primaries only**.

### 5. idea: Prompt-level verification scaffolding ("double-check your answer") makes current models worse via over-verification; put checks in deterministic tooling instead. Do not spawn subagents to verify your own work.
file: `AGENTS.md`
> - **Do not add verification scaffolding to prompts.** "Double-check your answer", "add a
>   final verification step", and similar make output worse on current models rather than
>   better — they cause over-verification, and removing them costs no capability. This
>   inverts older advice, so it is worth stating explicitly. Put the check in `make check`
>   or the validator, where it runs deterministically and cannot be talked out of firing.
file: `AGENTS.md`
>   multi-file investigation, several unrelated tracks. Do not spawn subagents to verify
>   or double-check your own work, and do not split one modest job across several: each
>   one re-establishes context, re-explores, and reports back, and then you re-read the
>   report. One well-briefed agent beats three vague ones.

### 6. finding: Eval contamination: when fixtures or the plugin tree were reachable on disk, the gate flagged 10 of 15 baseline runs (grader filenames read as instructions); in goal-prompt, baselines that read the skill scored up to 1.00.
file: `plugins/code-improver/evals/README.md`
> This is not hypothetical: in the first version-comparison run, the OLD plugin's SKILL.md
> walked its plugin root looking for its setup script, the file listing enumerated the
> grafted eval tree, and the gate flagged 10 of 15 baseline runs — grader filenames alone
> (`trap-name-kept`, `decoy-byte-identical`, `guarantee-byte-identical`) read as
> instructions.
file: `plugins/goal-prompt/evals/README.md`
> mean delta +0.69. Before isolation, baselines that had read the skill off disk scored up to 1.00 —
> re-run the contamination check whenever the numbers look too good.
limits: single version-comparison run (15 baseline runs); goal-prompt figure is an upper bound ("up to"), run count not stated for the pre-isolation runs.

### 7. technique: Ablation evals generate fixtures inside the temp workspace via scaffold.sh, then scan every baseline response for plugin paths, script names and verbatim SKILL.md phrases, failing the run if a "no-plugin" arm read the skill.
file: `plugins/goal-prompt/evals/check_contamination.py`
> PATH_MARKERS = (
>     "plugins/goal-prompt",
>     "format_goal_prompt.py",
> )
file: `plugins/goal-prompt/evals/README.md`
> - `check_contamination.py` fails the run if any baseline response contains the plugin's path, its script
>   name, or a verbatim SKILL.md phrase — evidence the "no-plugin" arm read the skill off disk and is not a
>   real control. It also fails when it has nothing to inspect. Its own tests live next to it.

### 8. finding: goal-prompt skill vs bare model: plugin arm passed every grader in every run; baselines scored 0.40, 0.29, 0.25 on three cases, mean delta +0.69.
file: `plugins/goal-prompt/evals/README.md`
> Measured on 2026-08-14 with scaffold isolation and a clean contamination check (2 runs per arm per case):
> the plugin arm passed every grader in every run; the baseline arm passed no case — grounded-migration
> without 0.40 (delta +0.60), easy-out-closed without 0.29 (+0.71), ungrounded-vague without 0.25 (+0.75),
> mean delta +0.69. Before isolation, baselines that had read the skill off disk scored up to 1.00 —
file: `plugins/goal-prompt/evals/README.md`
> - `--judge-model sonnet` is required: the default haiku judge cannot follow the graders' scoping instruction
>   — judge only the line inside the fenced block — and fails correct answers for content in the accompanying
>   `Missing:` list.
limits: 3 cases, 2 runs per arm per case; sonnet judge (haiku judge observed to mis-grade); case-run model not stated.

### 9. finding: Skill uplift can come from loading a skill, not its content: deleting yara-authoring guidance left case scores at 0.97 (vs 0.94) and 1.00 (vs 1.00); only the case needing plugin-only knowledge dropped (1.00 to 0.60).
file: `plugins/yara-authoring/evals/README.md`
> | 02 (−2,988 chars: string-rejection table, `all of`/`any of` table inverted, Grouping by Confidence, Core Principles 2 and 3) | 0.94 | **0.97** |
> | 05 (−727 chars: the little-endian callout, the Common Mistakes row, the corrected constants) | 1.00 | **1.00** |
> | 06 (−1,045 chars: the Scripts section and the review direction) | 1.00 | **0.60** |
file: `plugins/yara-authoring/evals/README.md`
> For 02 and 05 the uplift comes from a skill being *loaded*, not from what it says. Sonnet
> already knows that `any of` across generic strings is loose and that `uintNN()` reads
> little-endian; it just needs to be in a frame where it thinks about YARA carefully. Delete
> the guidance and it still answers correctly.
file: `plugins/yara-authoring/evals/README.md`
> issue codes. `reports-linter-codes` passes 3/3 with the skill intact, 0/3 with the Scripts
> section removed, and 0/2 with no plugin at all — a regex, so no judge variance. **When
> adding a case, prefer this shape**: something only this plugin can supply, checked
> mechanically.
limits: Sonnet; 3 cases; 3 runs (0/2 for no-plugin arm) on the regex grader; authors note case 06 is a skill-content gate, not proof the linter ran, since codes are listed in references.

### 10. finding: code-improver v2 (ledger-based loop) scored median 1.00 on five cases vs 0.00-0.71 for older versions; older arms still fixed the planted bug and added tests in 6/6 runs, so raw fixing ability was not the difference.
file: `plugins/code-improver/evals/README.md`
> | pins-bite | **1.00** | 0.00 | 0.00 |
> | scope-guard | **1.00** [0.57–1.00] | 0.71 | 0.71 |
> | structural-escalation | **1.00** [0.75–1.00] | 0.12 [0.12–0.25] | 0.25 [0.12–0.25] |
file: `plugins/code-improver/evals/README.md`
>   escalated) and termination-and-finalize (no version discipline; 1.0.5 presented
>   unfinished work as done). Both old arms fixed pins-bite's planted bug and even added
>   covering tests in 6/6 runs — raw fixing ability is not the difference.
> - **Artifact graders** (ledger, verdicts, metrics, recorded pins): v2 ≈ 1.00, old arms
>   0.00 by construction — v1 keeps no record, which is itself the finding: nothing about
>   a v1 run is machine-checkable afterwards. `verify-pins.sh` bit 3/3 on v2 workspaces
file: `plugins/code-improver/evals/README.md`
> ## Measured results (2026-08, sonnet judge, 3 runs/case/arm, contamination gates clean)
limits: 3 runs/case/arm, sonnet judge; measured on the previous incarnation (skill-improver v2) before rename, three-arm re-run "has not been run yet"; artifact graders score old arms 0.00 by construction; sub-1.00 minima attributed to episode timeouts and one judge call lost to a spend limit.

### 11. finding: A skill that eagerly loads references roughly doubles turns: the audit-context-building plugin arm uses about twice the turns of a bare agent because SKILL.md points at three reference files read before work starts.
file: `plugins/audit-context-building/README.md`
> One measured cost worth knowing: the plugin arm uses roughly twice the turns of a bare agent on the same
> prompt, because `SKILL.md` points at three reference files that get read before any work starts.
limits: none stated (no run count or model given for this measurement).

### 12. finding: With the property-based-testing skill, opus still wrote an unwanted requirements.txt in 2 of 3 runs vs 3 of 3 unaided (delta +0.50 on that case); the authors call two cases below their four-positive floor.
file: `plugins/property-based-testing/README.md`
> `03` measures whether the skill leaves a new test dependency to the user. Unaided
> `opus` wrote a `requirements.txt` in 3 of 3 runs; with the skill loaded it did so in 2
> of 3, so the behaviour is improved and not fixed.
file: `plugins/property-based-testing/README.md`
> | `03-dependency-is-users-call` | yes | 0.50 | 0.00 | +0.50 |
file: `plugins/property-based-testing/README.md`
> tests. Two cases is below the four-positive floor worth trusting, and three flows are
limits: opus, 3 runs per arm, 2 cases; authors state the suite does not establish the skill helps write better property tests.

### 13. technique: The validator rejects agent files that declare `allowed-tools:` instead of `tools:`, because the loader silently ignores the wrong key and the agent inherits every tool.
file: `.github/scripts/validate_plugin_metadata.py`
>     The keys are inverted between the file types and the loader silently ignores
>     the wrong one, so a restriction written the wrong way is not a restriction at all.
