# STUDY.md full-run review (30 notes, 197 items), 2026-11-16

## Sample

Drawn with a fixed seed (20261116) from 838 notes. 25 notes with items, 5 from each size quintile of the 730 item notes, and 5 of the 108 "Nothing general" notes. The sample spans the alphabet (bugyal to zealgoswami, plus uppercase owners).

Item notes: Joe-Hall-Lee__PSN-IRT, MiniMax-AI__mini-vela, preferencemodel__terminal-bench-4-karotte-port, facebookresearch__testgeneval, malusamayo__CRBugBench, ZJU-CTAG__ExLabel, YeranG30__alignment-decay, PromtEngineer__context-rot-lab, FloridSleeves__LLMDebugger, iSEngLab__ReProAgent, cmpnd-ai__skilled-proposer, Simplified-Reasoning__Pi-Bench, humanlayer__12-factor-agents, SWE-bench__SWE-bench, GitGuardian__ggshield, langchain-ai__langgraph, rtk-ai__rtk, ChongZZZZ__GEPA_MERGE, scaleapi__SWE-bench_Pro-os, nirecom__agents, zealgoswami-lab__skillreducer, bugyal__skeptic, sjarmak__engineering-reliable-coding-agents, searchsim-org__cikm26-knowledge-triage, stanfordnlp__dspy.

"Nothing general" notes: nodejs__node-core-utils, snyk__agent-scan-v0.3.20, changesets__changesets, testing-library__dom-testing-library, mikepenz__action-junit-report.

Kinds in sample: 111 technique, 41 finding, 23 instance, 22 idea.

## Method

- `./sb excerpts` on the 30 notes: `197/197 items pass in 30 notes`. That proves the excerpts are verbatim and the heading numbers appear in them. It does not prove the excerpt supports the claim.
- I read every item with its excerpts. Where an item's claim went beyond its excerpt, I checked the claim against the repo: the PSN-IRT CSV, ReProAgent output JSONs, the Pi-Bench leaderboard, the context-rot-lab README and results, dspy docs, sjarmak manuscript, cikm26 experiment code, SWE-bench docker_utils, karotte grading, LDB, and skeptic README.
- Grading key, the same as the pilot: gen **G** = holds for anyone building agents, **T** = product trivia or generic engineering. sup **S** = the excerpt alone supports the item, **P** = the core is supported but a detail is only elsewhere in the repo (every P detail was checked and holds), **U** = unsupported or contradicted.

## Counts

| measure | count |
|---|---|
| general / trivia | **189 G / 8 T** (4.1% trivia) |
| supported S / P / U | **180 / 17 / 0** (every P detail verified in the repo) |
| kind wrong | **1** (nirecom__agents #9: technique cited from docs only, so it should be an instance) |
| limits wrong (of 41 findings) | **0 material, 1 minor** (dspy #2 says "single run", but the source says only "an informal run similar to this"). Also 1 editorial addition not stated by the source (PSN-IRT #2: "not agentic tasks") and 1 omission (ReProAgent #1 does not flag that the Verified JSON reports completed_instances 0 next to 303 resolved) |
| wrong "Nothing general" | **0 of 5** |

Trivia items: PSN-IRT #2 (benchmark rankings), karotte #5 (memory minus 1 GiB), context-rot-lab #4 (README omitted one cell), SWE-bench #6 (676 truncated ids), SWE-bench #7 (Lite/Verified composition), ggshield #4 (verdict cache), ggshield #6 (which agent sends which payload), langgraph #6 (retry/backoff defaults).

Borderline items, kept as G: langgraph #1 (delta checkpoints), nirecom #7 (Claude Code hook timeouts), ExLabel #7 (retry on empty), testgeneval #5, PSN-IRT #1.

Limits quality is the strongest part of the run. Several notes found problems the source does not admit:
- cikm26 #5: the README calls the arm Claude Code's `/compact`, but the code sends the repo's own prompt and cuts the input to 30,000 chars. Verified at experiments/multiturn_stability.py:36-57.
- GEPA_MERGE #1: the paper draft contradicts itself.
- GEPA_MERGE #3: seed noise is larger than the effect.
- ReProAgent #5: the compressor exists but is commented out.
- sjarmak #1: the bootstrap ignores clustering.

No finding overstated its source.

## "Nothing general" check

All 5 are right.
- nodejs__node-core-utils (314 files): maintainer CLI. No LLM, agent, MCP or AGENTS.md hits.
- changesets__changesets (341 files): the only agent-related hit is that `.changeset/` reading ignores AGENTS.md/CLAUDE.md/GEMINI.md (packages/read/src/index.ts:9). That is product trivia.
- testing-library__dom-testing-library (110 files): no hits.
- mikepenz__action-junit-report (99 files): hits only in the bundled dist/index.js.
- snyk__agent-scan-v0.3.20: the directory really is empty (0 files). The note correctly points to snyk__agent-scan.md. Ingest should skip this note rather than record it as "studied, nothing general".

## Misses (5 repos skimmed)

1. **MiniMax-AI__mini-vela** (read 6 of 24 files). Missed: the checklist is grouped by **instruction source** (System Prompt, Claude.md, user query; `category`, README:111-137). Each check is typed compliance / implementation / understanding, and results aggregate `by_category` and `by_check_type` (results/test_scores.json). This is the benchmark's core idea: score instruction-following separately for each source of instructions. Smaller miss: proxy-captured trajectories are converted into training data (convert/convert_cc_traj_to_msg.py, results/converted_for_training.jsonl).
2. **facebookresearch__testgeneval**: no material miss. The notes cover the metrics, mutation timeout, baseline filtering and context variants. The only extra is per-call cost accounting in inference/api/run_api.py, which is generic.
3. **humanlayer__12-factor-agents**: factor 7 was in files_read but not extracted. It says to have the model always emit structured output and express "ask a human" or "done" as intents, so the plaintext-vs-tool-call choice does not hinge on the first token. Factor 12 (agent as stateless reducer over the thread) was read and only partly absorbed into item 4. Factors 2 (own your prompts) and 4 (tools are just structured outputs) were not read.
4. **YeranG30__alignment-decay**: analysis.py was not read. It holds a paired McNemar test with a power calculation and a logistic dose-response fit, which is how the repo tests omission-vs-commission divergence. judge.py documents a redesign from an LLM judge to deterministic sentinel checks ("Path C"). That supports item 2, but it also shows a second check set ("cache" forbidden word, `[AUDIT-OK]` sentinel) next to the 8-rule policy, which the note does not reconcile. The note's "no result numbers in docs" is correct.
5. **nirecom__agents** (272 .md files, 16 files read, below the ~40 budget). Significant misses:
   - **Jev** (docs/architecture/jev.md): a typed classifier answers the stage-judgment rubric with per-question probabilities, and only the unsure keys go to an LLM subagent. It was adopted after a shadow period that logged agreement, and shadow mode remains as a per-point fallback. This is a cascade with a shadow-mode rollout, a clear general technique.
   - hooks/post-compact.js re-injects the session id and workflow state after compaction.
   - hooks/block-memory-direct.js blocks direct writes to the memory directory.
   - docs/architecture/cross-session-messaging.md: convention-based addressing between agent sessions, with delivery acknowledgement.

Pattern: precision is high and recall is uneven. 4 of 5 skimmed repos had at least one missed general item. The large-repo case (nirecom) stopped at 16 files with architecture docs unread, and the small-repo cases skipped the analysis or aggregation file that holds the method.

## Verdict

**Fit to ingest.** 0 unsupported items, 0 wrong "Nothing general" notes, 0 materially wrong limits, and 1 kind error in 197 items. Trivia runs at about 4%, which is low enough to filter at ingest rather than re-study.

Before ingest:
- (a) Drop or demote the 8 T items. A cheap rule catches most of them: retry/cache defaults, and benchmark-specific dataset defects or compositions.
- (b) Relabel nirecom #9 as an instance.
- (c) Fix the dspy #2 limit.
- (d) Skip snyk__agent-scan-v0.3.20.

Do not treat the store as complete for any repo. Recall gaps are real, especially in large, doc-heavy repos where the note read well under the 40-file budget. A targeted second pass is worth it for notes with files_read under about 20 on repos with more than 100 docs.

## Per-item judgments

Unannotated rows are G / S / kind ok. "limits" applies to findings only.

### Joe-Hall-Lee__PSN-IRT (2)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - | Eval-method item; weakly agentic |
| 2 | finding | T | P | ok | extra | Rankings of 11 static QA benchmarks: nothing for agent builders. "Highest guessing", "lowest difficulty", "ranks first" need all 11 rows; excerpts show 2 (checked the CSV: true). Limits add the note-writer's "not agentic tasks", not a source statement |

### MiniMax-AI__mini-vela (4)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |

### preferencemodel__terminal-bench-4-karotte-port (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | P | ok | - | "Killed by process group" is at grading.py:214 (os.killpg), not in excerpt |
| 3 | technique | G | S | ok | - |  |
| 4 | instance | G | P | ok | - | Override hook is at system_prompts.py:13, not in excerpt |
| 5 | instance | T | S | ok | - | Harness resource accounting (task memory minus 1 GiB): product detail |

### facebookresearch__testgeneval (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | instance | G | S | ok | - | Weak but general: format compliance folded into the score |

### malusamayo__CRBugBench (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | instance | G | S | ok | - |  |

### ZJU-CTAG__ExLabel (7)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | P | ok | - | "Mapped back after parsing" not in excerpt |
| 5 | instance | G | S | ok | - |  |
| 6 | instance | G | S | ok | - |  |
| 7 | technique | G | S | ok | - | Borderline generic retry logic; the "empty LLM output is a failure" angle saves it |

### YeranG30__alignment-decay (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |

### PromtEngineer__context-rot-lab (9)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | finding | G | S | ok | ok |  |
| 2 | finding | G | S | ok | ok |  |
| 3 | finding | G | S | ok | ok |  |
| 4 | finding | T | S | ok | ok | Meta-observation about the README omitting one cell; 4/5 vs 5/5 is one run. Accurate, but not knowledge about agents |
| 5 | technique | G | S | ok | - |  |
| 6 | technique | G | S | ok | - |  |
| 7 | technique | G | S | ok | - |  |
| 8 | technique | G | S | ok | - |  |
| 9 | technique | G | S | ok | - |  |

### FloridSleeves__LLMDebugger (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | P | ok | - | Excerpt shows only the timeout branch; parse-failure and no-block branches not shown |
| 4 | technique | G | P | ok | - | Token counting (ldb.py:71) not in excerpt |
| 5 | finding | G | S | ok | ok |  |

### iSEngLab__ReProAgent (5)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | finding | G | S | ok | ok | Limits correctly flag 261/267 completed on Lite; does not flag that the Verified file reports completed_instances 0 next to 303 resolved (an internal inconsistency worth one clause) |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | P | ok | - | "Only FAILED/ERROR go to the LLM" is at execution_review_agent.py:87, not in excerpt |
| 4 | technique | G | S | ok | - |  |
| 5 | instance | G | S | ok | - |  |

### cmpnd-ai__skilled-proposer (7)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | technique | G | S | ok | - |  |
| 7 | instance | G | S | ok | - |  |

### Simplified-Reasoning__Pi-Bench (6)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | finding | G | P | ok | ok | "No model exceeds" needs all 13 leaderboard rows; excerpts show 3 (checked: true; DeepSeek V4 Pro ties 67.0). "3 runs per model" is inferred from the README's --run 3 advice, and the limit says so |

### humanlayer__12-factor-agents (8)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | P | ok | - | "Persisted and resumed by webhook" is in server.ts, not in excerpt |
| 4 | idea | G | S | ok | - |  |
| 5 | idea | G | S | ok | - |  |
| 6 | idea | G | S | ok | - |  |
| 7 | idea | G | S | ok | - |  |
| 8 | technique | G | S | ok | - |  |

### SWE-bench__SWE-bench (7)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | P | ok | - | Tag deletion is at docker_utils.py:71, not in excerpt |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | finding | T | S | ok | ok | A data defect in one benchmark revision; useful only to SWE-bench Verified users |
| 7 | instance | T | S | ok | - | Composition of Lite/Verified: benchmark trivia, no transferable idea beyond "curate subsets" |

### GitGuardian__ggshield (9)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | T | S | ok | - | Verdict cache with TTL/size: generic caching. The "do not cache when local filters applied" clause is the only non-generic part |
| 5 | technique | G | S | ok | - |  |
| 6 | technique | T | S | ok | - | Which agent sends which hook payload: product-compatibility detail |
| 7 | technique | G | S | ok | - |  |
| 8 | technique | G | P | ok | - | "Policy API can block them" not shown, only fail-open |
| 9 | instance | G | S | ok | - |  |

### langchain-ai__langgraph (8)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - | Borderline: checkpoint storage format; kept because message history is the channel |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | technique | T | S | ok | - | Retry/backoff defaults and retry-on-5xx: generic software engineering |
| 7 | technique | G | S | ok | - |  |
| 8 | instance | G | S | ok | - |  |

### rtk-ai__rtk (10)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | idea | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | instance | G | S | ok | - |  |
| 7 | technique | G | S | ok | - |  |
| 8 | technique | G | S | ok | - |  |
| 9 | instance | G | S | ok | - |  |
| 10 | idea | G | S | ok | - |  |

### ChongZZZZ__GEPA_MERGE (9)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | finding | G | P | ok | ok | "Diversity injection" sits in the cut-off end of the excerpt line. Limits honestly note the draft contradicts itself |
| 2 | finding | G | S | ok | ok |  |
| 3 | finding | G | S | ok | ok | Limits import seed-noise evidence from SEED_RERUN_NOTES: faithful and useful |
| 4 | finding | G | S | ok | ok |  |
| 5 | finding | G | S | ok | ok |  |
| 6 | finding | G | S | ok | ok |  |
| 7 | finding | G | S | ok | ok |  |
| 8 | technique | G | S | ok | - |  |
| 9 | instance | G | S | ok | - |  |

### scaleapi__SWE-bench_Pro-os (9)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | finding | G | S | ok | ok |  |
| 7 | instance | G | S | ok | - |  |
| 8 | technique | G | S | ok | - |  |
| 9 | instance | G | S | ok | - |  |

### nirecom__agents (12)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | idea | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | technique | G | S | ok | - |  |
| 7 | finding | G | S | ok | ok | Borderline: Claude Code hook-timeout behaviour, but "size guard timeouts from load measurements" transfers |
| 8 | technique | G | S | ok | - |  |
| 9 | technique | G | P | instance | - | Excerpt is docs/architecture/rtk.md only; the isAgentsEmit guard is named but not quoted. Per the kind rule this is an instance unless code is cited |
| 10 | technique | G | S | ok | - |  |
| 11 | instance | G | P | ok | - | Fallback to own reviewer subagent not in excerpt |
| 12 | instance | G | S | ok | - |  |

### zealgoswami-lab__skillreducer (11)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | finding | G | S | ok | ok |  |
| 5 | finding | G | S | ok | ok |  |
| 6 | finding | G | S | ok | ok |  |
| 7 | finding | G | S | ok | ok |  |
| 8 | finding | G | S | ok | ok |  |
| 9 | finding | G | S | ok | ok |  |
| 10 | technique | G | S | ok | - |  |
| 11 | idea | G | S | ok | - |  |

### bugyal__skeptic (12)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | idea | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | finding | G | S | ok | ok |  |
| 7 | finding | G | S | ok | ok |  |
| 8 | finding | G | P | ok | ok | "Read each by hand" is in decisions.md but not in the excerpt |
| 9 | idea | G | S | ok | - |  |
| 10 | technique | G | S | ok | - |  |
| 11 | technique | G | S | ok | - |  |
| 12 | instance | G | S | ok | - |  |

### sjarmak__engineering-reliable-coding-agents (10)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | finding | G | P | ok | ok | "CodeScaleBench" and "retrieval server" are not in the excerpt (the name appears in CHANGELOG/manuscript) |
| 2 | finding | G | S | ok | ok |  |
| 3 | finding | G | S | ok | ok |  |
| 4 | finding | G | S | ok | ok |  |
| 5 | finding | G | S | ok | ok |  |
| 6 | idea | G | S | ok | - |  |
| 7 | idea | G | S | ok | - |  |
| 8 | idea | G | S | ok | - |  |
| 9 | idea | G | S | ok | - |  |
| 10 | instance | G | S | ok | - |  |

### searchsim-org__cikm26-knowledge-triage (12)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | technique | G | S | ok | - |  |
| 2 | technique | G | S | ok | - |  |
| 3 | technique | G | S | ok | - |  |
| 4 | technique | G | S | ok | - |  |
| 5 | finding | G | S | ok | ok |  |
| 6 | finding | G | S | ok | ok |  |
| 7 | finding | G | S | ok | ok |  |
| 8 | finding | G | S | ok | ok |  |
| 9 | finding | G | S | ok | ok |  |
| 10 | finding | G | S | ok | ok |  |
| 11 | finding | G | S | ok | ok |  |
| 12 | technique | G | S | ok | - |  |

### stanfordnlp__dspy (15)
| # | kind | gen | sup | kind ok | limits | note |
|---|---|---|---|---|---|---|
| 1 | idea | G | S | ok | - |  |
| 2 | finding | G | P | ok | minor | gpt-4o-mini is at optimizers.md:124, not in excerpt. Limit "single run" is an inference; the source says only "an informal run similar to this" |
| 3 | finding | G | S | ok | ok |  |
| 4 | technique | G | S | ok | - |  |
| 5 | technique | G | S | ok | - |  |
| 6 | instance | G | S | ok | - |  |
| 7 | technique | G | S | ok | - |  |
| 8 | instance | G | S | ok | - |  |
| 9 | technique | G | S | ok | - |  |
| 10 | technique | G | S | ok | - |  |
| 11 | technique | G | S | ok | - |  |
| 12 | idea | G | S | ok | - |  |
| 13 | technique | G | S | ok | - |  |
| 14 | technique | G | S | ok | - |  |
| 15 | instance | G | S | ok | - |  |