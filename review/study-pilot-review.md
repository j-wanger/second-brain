# STUDY.md pilot review (12 repos, 115 items), 2026-11-16

## Excerpt check

`./sb excerpts <12 notes>` -> `excerpts: 115/115 verified in 12 notes` (exit 0).
This checks only that each excerpt is verbatim in the file. It does not check that the excerpt supports the item.

## Grading key

- General: **G** = holds for anyone building agents; **T** = product trivia, generic non-agent engineering, or marketing.
- Supported: **S** = the excerpt alone supports the item text, numbers included. **P** = the excerpt supports the core claim, but some numbers or details in the item text appear only elsewhere in the repo. I checked each P detail against the repo and all of them hold, except where noted. **U** = the excerpt does not support the item, or contradicts it.
- Kind: ok, or the kind it should be.

## Per-item judgments

### aaif-goose__goose (15)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | technique | G | P | 200,000 default is at large_response_handler.rs:5, not in the excerpt |
| 2 | technique | G | P | Schema fields (intent, pending tasks) are not in the excerpt |
| 3 | technique | G | P | Excerpt shows only the array; "middle outward" is at summarize.rs:36 |
| 4 | technique | G | S | |
| 5 | technique | G | P | 0.8 default is not in the excerpt (verified) |
| 6 | technique | G | P | "Half of max turns" is at moim.rs:156, not in the excerpt |
| 7 | instance | G | S | |
| 8 | idea | G | P | "Returned as tool results, loop continues" is not in the excerpt |
| 9 | technique | G | P | JS sandbox and intermediate-results claims are not in the excerpt |
| 10 | finding | G | P | 89 tasks, 1 trial, 100-turn cap and $206.43 are outside the excerpt. Not flagged in the item: with a single trial, a 6.7pp gap may be noise |
| 11 | technique | G | S | |
| 12 | technique | G | S | |
| 13 | technique | G | P | "Biased to allow" is in the prompt at adversary_inspector.rs:25 |
| 14 | technique | G | S | |
| 15 | instance | G | P | Minimal-tool-use rules are outside the excerpt |

### chroma-core__context-rot (8)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | finding -> **idea** | G | S | The note admits there are no numbers. A finding with no measurement is not a finding |
| 2 | idea | G | P | 113k is at longmemeval/README.md:11 |
| 3 | technique | G | P | Low lexical similarity and sentence-boundary insertion are not in the excerpt |
| 4 | technique | G | S | |
| 5 | technique | G | P | Random insertion positions are not in the excerpt |
| 6 | technique | G | P | 25 to 10,000 is at run_repeated_words.py:37 |
| 7 | technique | G | P | 100 max tokens is not in the excerpt |
| 8 | technique | **T** | S | Resumable CSV batch job: generic data engineering, nothing agentic |

### agentsmd__agents.md (4)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | instance | G | S | |
| 2 | technique -> **instance** | G | S | The note says no code implements this. STUDY defines technique as "as the code shows it" |
| 3 | technique -> **instance** | G | S | Same: a stated convention, not a mechanism |
| 4 | instance | G | S | |

### Aider-AI__aider (12)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | finding | G | P | "89-task" is at line 30 of the post |
| 2 | idea | G | S | |
| 3 | finding | G | P | 30-50% is at line 238, not in the excerpt |
| 4 | finding | G | P | 133 problems, 5 runs, strict mode and 0.4 come from lines 101-170 |
| 5 | technique | G | P | Tree-sitter and personalized PageRank are not in the excerpt |
| 6 | technique | G | P | x50 and sqrt are at repomap.py:509-512, outside the excerpt |
| 7 | technique | G | P | Cache breakpoints are at chat_chunks.py:28-53 |
| 8 | technique | G | P | 1024 and depth 3 are verified; the "background thread" claim is unverified |
| 9 | technique | G | P | Lint-then-test order is outside the excerpt; the cap of 3 is at base_coder.py:101 |
| 10 | technique | G | S | |
| 11 | finding | G | P | "Improved many models" is not in the excerpt |
| 12 | finding | G | P | "6 tries" and alternating models are at lines 67-71 |

### basicmachines-co__basic-memory (12)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | instance | G | S | |
| 2 | finding | G | P | Recall and QA numbers come from the table, not the excerpt. Missing caveats: n=60; mem0 ran in raw-add mode (infer=false), which the file itself flags as a fairness issue; vendor's own benchmark |
| 3 | finding | G | P | Drops caveats: n=60, and the SUPERSEDED banner (item 2 carries it, item 3 does not). The excerpt says "qwen2.5:3b-class answering" while the file header says the answerer was haiku-4-5, and the item hides that conflict. "Wins only while corpus fits" is the authors' gloss, stated as a result |
| 4 | finding | G | **U** | Item says 0.475->0.611 and 5/63->40/63 (the +FTS baseline). The excerpt says 0.439->0.611 and 4->40 (the main baseline). Both are in the table, but the excerpt contradicts the item's numbers. Also drops the superseded flag |
| 5 | technique | G | P | 156/1,540 is at benchmarks/README.md:92, a different file from the one cited |
| 6 | technique | G | P | "Targeted line ranges" and "bounds model-visible output" are not in the excerpt |
| 7 | technique | G | S | |
| 8 | technique | G | S | |
| 9 | technique | G | P | Borderline: the excerpt is a FastMCP quirk; the general point is the empty vs failed vs not-indexed distinction |
| 10 | technique | G | P | 423 is not in the excerpt |
| 11 | technique | G | P | Frequency and checkpoint are not in the excerpt |
| 12 | technique | G | P | Weekly cadence and "delete only when told" are not in the excerpt |

### codeprakhar25__context-files-coding-agents (8)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | finding | G | S | |
| 2 | finding | G | S | |
| 3 | finding | G | P | p=0.250 (n=4, exploratory) is in paper/data/key_numbers.md:64-65 |
| 4 | finding | G | P | 0/3 cells are in key_numbers.md:41-49 |
| 5 | technique | G | P | Deleting context files in every arm is not in the excerpt |
| 6 | technique | G | P | The detach/refs/reflog/gc steps are not in the excerpt |
| 7 | technique | G | P | The layer list is not in the excerpt. The allow-side vs deny-side claim is Claude Code product trivia inside an otherwise general item |
| 8 | technique | G | S | |

### continuedev__continue (10)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | technique | G | P | Buffer constants are at countTokens.ts:368-377 |
| 2 | technique | G | P | 15,000 and 0.8 are at compaction.ts:19-20 |
| 3 | technique | G | P | 100000/5000 and the head/tail hint are outside the excerpt (readFile.ts:12-13, 106) |
| 4 | technique | G | P | Defaults live in runTerminalCommand.ts:26-27, not in the cited file |
| 5 | technique | G | S | |
| 6 | technique | G | S | |
| 7 | technique | G | P | Rerank-failure fallback is at line 120-122 |
| 8 | technique | G | S | |
| 9 | instance | G | P | Product defaults, but the general lesson holds: removing edit tools is not read-only while shell remains |
| 10 | instance | G | P | Wildcard policy is at executor.ts:86 |

### disler__claude-code-hooks-mastery (9)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | technique | G | P | The excerpt shows only validate_new_file; the heading checks are in lines 14-25 of the same file |
| 2 | technique | G | S | |
| 3 | technique | G | P | Says "lint/type", but this validator is ruff only (types come from a separate ty_validator, not read). Write/Edit matcher verified in builder.md |
| 4 | idea -> **instance** | G | S | A config showing maker/checker, tagged (unmeasured). That is an instance by STUDY's own definition |
| 5 | idea | G | S | |
| 6 | technique | G | P | rm -rf and exit 2 are not in the excerpt |
| 7 | technique | G | P | Branch, issues and CONTEXT.md names are outside the excerpt |
| 8 | technique | G | S | |
| 9 | idea -> **instance** | **T** | S | README marketing ("vs vibe coding"). The substance duplicates item 1 |

### ASSERT-KTH__agentic-evals-lab (10)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | idea | G | P | Default False is at train_grpo.py:87 |
| 2 | idea | G | S | |
| 3 | technique | G | S | |
| 4 | technique | G | S | |
| 5 | instance | G | S | |
| 6 | technique | G | P | Eval-config limits are outside the excerpt |
| 7 | technique | G | S | |
| 8 | idea -> **(question)** | G | S | An open research question, not a claim. Should be an instance at most, or dropped |
| 9 | instance | G | P | Temperature-paired configs are outside the excerpt |
| 10 | instance | **T** | **U** | Anecdote about Codex CLI and o4-mini. The "Qwen tool-call failures past 8 concurrent" part is not in the excerpt, and DIARY.md:50-54 is about vLLM request reliability and ends "8 works fine" |

### FoundationAgents__AFlow (8)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | technique | G | P | lambda 0.3 and alpha 0.2 are at data_utils.py:16-17; top-k and seed round are not in the excerpt |
| 2 | technique | G | P | Exact-match rejection is at optimizer.py:176-181 |
| 3 | technique | G | P | 3 = DEFAULT_LOG_SAMPLES (line 18) |
| 4 | idea | G | S | |
| 5 | technique | G | P | 5 runs = validation_rounds (optimizer.py:45) |
| 6 | technique | G | P | 30 s and 3 attempts are at operators.py:199, 246 |
| 7 | technique | G | S | |
| 8 | instance | **T** | P | An argparse help string. Using two models is not an idea worth a store item; cost tracking is not shown |

### arisvas4__codified-context-infrastructure (9)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | idea | G | S | |
| 2 | idea | G | P | "Tables over prose" is not in the excerpt |
| 3 | technique | G | P | Tiers and 2 shows are at drift-check:37-63; the last-10-commits detail is unverified |
| 4 | technique | G | P | Threshold 50 is at line 37 |
| 5 | technique | G | P | Confidence cutoffs are at server.py:1376 |
| 6 | technique | G | P | |
| 7 | technique | G | P | The excerpt is one heading line, too thin to support the item |
| 8 | technique | G | S | |
| 9 | finding | G | P | Only the amplification row is in the excerpt; the caveats are confirmed in data-collection-methodology.md:24, 54 |

### cyrusagents__cyrus (10)
| # | kind | gen | sup | note |
|---|---|---|---|---|
| 1 | technique | G | P | Uncommitted and unpushed checks are at RunnerConfigBuilder.ts:791-850 |
| 2 | technique | G | S | |
| 3 | instance | G | S | |
| 4 | technique | G | P | Sequential sub-issues and the template are outside the excerpt |
| 5 | technique | G | P | Dedup and "do not mention" are at lines 68-69 |
| 6 | technique | G | P | |
| 7 | technique | G | P | 2 of 4 is in the log lines at 147-184 |
| 8 | idea | G | P | |
| 9 | idea | G | P | Narrow (for teams wrapping agent CLIs); the Codex event names are not in the excerpt |
| 10 | technique | **T** | P | Counting semaphore for webhook bursts: generic server engineering |

## Totals (115 items)

- General / trivia: **110 / 5** (trivia: context-rot 8, disler 9, ASSERT 10, AFlow 8, cyrus 10). Borderline general: basic-memory 9, codeprakhar 7, cyrus 9, continue 9.
- Supported / unsupported: **113 / 2** (unsupported: basic-memory 4, ASSERT 10). Of the 113, **40 are supported by the excerpt alone** and **73 need text from elsewhere in the repo**. I spot-checked those 73; all hold except two unverified minor details (aider 8 "background thread", arisvas 3 "last 10 commits").
- Kind wrong: **6** (context-rot 1, agents.md 2 and 3, disler 4 and 9, ASSERT 8).
- Dropped caveats in findings: basic-memory 2, 3 and 4 (n, superseded, fairness note, model conflict); goose 10 (single trial).

## Misses: general items in 4 repos the notes did not extract

**aaif-goose__goose**
1. Technique: incremental tool-pair summarization, separate from whole-history compaction. Once the count of agent-visible tool calls exceeds a cutoff of `(3 * effective_limit / 20_000).clamp(10, 500)`, the oldest call/response pairs are summarized in batches, and the latest N are never summarized. File: `crates/goose/src/context_mgmt/mod.rs`. Excerpts: `    (3 * effective_limit / 20_000).clamp(10, 500)` and `    // Never summarize the last N tool calls (current turn)`. This file is in the note's files_read.
2. Instance: skills by progressive disclosure. Only names and descriptions go into the instructions at session start; full instructions load when a request matches. File: `documentation/docs/guides/context-engineering/using-skills.md`. Excerpt: "When a session starts, goose adds discovered skill names and descriptions to its instructions. During the session, goose can load a skill's full instructions when:"

**Aider-AI__aider** (the note read 6 of about 30 posts)
1. Finding: model-serving settings silently change agent scores. Ollama's default 2k window "silently discards data that exceeds it", with "catastrophic effects on performance, without throwing obvious hard errors"; quantization and output-token limits also move results. File: `aider/website/_posts/2024-11-21-quantization.md` (lines 43-50).
2. Finding: edits returned through the function-calling API scored worse than whole-file plain markdown for all GPT-3.5/4 models. This is the 2023 precursor that corroborates item 4. File: `aider/website/_posts/2023-07-02-benchmarks.md:49`. Excerpt: "**Function calls performed worse.**"

**continuedev__continue**
1. Technique: tolerant edit matching as an ordered cascade: exactMatch, then trimmedMatch, caseInsensitiveMatch, whitespaceIgnoredMatch, with whitespace-stripped matches mapped back to original offsets. It is the counterpart of Aider's flexible patching. File: `core/edit/searchAndReplace/findSearchMatch.ts:303-307`.
2. Technique: degenerate-output guards applied while streaming. Generation stops after a line repeats 3 times (`const MAX_REPEATS = 3;`), at the start of the known suffix, and at a line similar to the next existing line. File: `core/autocomplete/filtering/streamTransforms/lineStream.ts:604-616` and `StreamTransformPipeline.ts`.

**disler__claude-code-hooks-mastery**
1. Instance: on-demand context priming. A `/prime` command runs `git ls-files` and reads a curated `ai_docs/` set of local copies of third-party docs, in place of always-on instructions. File: `.claude/commands/prime.md`. Excerpt: "description: Load context for a new agent session by analyzing codebase structure, documentation and README"
2. Technique: a meta-agent that writes sub-agent definitions and fetches current documentation first, so generated configs track the live feature. File: `.claude/agents/meta-agent.md:15`. Excerpt: "**0. Get up to date documentation:** Scrape the Claude Code sub-agent feature to get the latest documentation: "

Pattern: half of the misses sit in files the note read or in directories next to them (goose context_mgmt, continue core/edit). The other half sit in docs the 30-file cap pushed out (aider posts).

## Verdict

STUDY.md is close to ready. Scope is right: none of the 115 items carries na-na framing, 110 are general, and the misses are recall gaps, not bias. It is not ready to run unchanged on 838 repos.

What to fix, in order:
1. **The excerpt does not have to carry the item's claims.** 73 of 115 items state numbers or details found only outside the excerpt, and `sb excerpts` passes them all because it checks only that the text is verbatim. One item (basic-memory 4) has an excerpt that contradicts its own numbers. Fix in STUDY.md and sb: allow several excerpts per item, and make `sb excerpts` fail when a number in the item heading appears in none of its excerpts. That is cheap, mechanical, and closes most of the gap before the second verifier runs.
2. **Tighten the kind rules.** No code means instance, not technique. A finding needs a number. `(unmeasured)` belongs only on instance. An open question is not an idea.
3. **Findings must carry their stated limits**: n, trials, superseded status, and the authors' own fairness notes.
4. **Reading order for doc-heavy repos**: list every docs and posts title first and pick by topic before spending the 30-file budget. Re-scan files already read for mechanisms next to the ones extracted.

Also drop generic engineering items (semaphores, resumable CSV jobs) and README marketing.
