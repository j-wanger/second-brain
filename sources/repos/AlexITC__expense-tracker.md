---
repo: AlexITC__expense-tracker
url: https://github.com/AlexITC/expense-tracker
commit: 01bcf510d0f1cf7ee57d67c60d02e67ccf7783da
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, claude/README.md, claude/implement.sc, claude/review.sc, claude/orca-checks.scala, claude/hooks/post-checkout, .orca/reviewers/architecture.md, .orca/reviewers/tests.md, .orca/reviewers/test-isolation.md, .orca/reviewers/feature-parity.md, .orca/reviewers/coding-patterns.md, docs/design-decisions.md, tools/README.md, tools/score.py, server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala, server/src/main/scala/net/wiringbits/services/AiStatementExtractor.scala, server/src/main/scala/net/wiringbits/apis/RealBedrockClient.scala, server/src/main/scala/net/wiringbits/scripts/StatementPipelineEval.scala, server/src/main/scala/net/wiringbits/services/StatementSuggestionsService.scala, server/src/main/scala/net/wiringbits/services/JevStatementSuggestionsService.scala, server/src/main/scala/net/wiringbits/services/DocumentClassifier.scala, server/src/main/scala/net/wiringbits/models/documents/DocumentClassification.scala]
---
A Scala (Play + Scala.js) personal expense tracker built largely by coding agents. It holds two agent-relevant parts: an Orca plan-implement-review flow with per-concern reviewer agents as blocking gates, and an LLM bank-statement extraction pipeline gated by deterministic arithmetic reconciliation.

## Items

### 1. technique: Statement extraction is a ladder of richer, costlier input representations (PDF text, BDA markdown, Textract tables plus text, BDA custom); each rung runs only if the previous result failed to reconcile, and the best result is kept
file: `server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala`
> /** The shared statement-extraction ladder, used by BOTH the draft-import flow and the reprocess task so they behave
>   * identically. Each rung is reconcile-gated and the ladder keeps the best result (one that reconciles wins, else the
>   * smallest gap to the balance). A richer representation is tried only when the cheaper one didn't reconcile:
file: `server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala`
>     def rung(prev: ExtractionResult, stage: ExtractionSource, input: Future[Option[String]]): Future[ExtractionResult] =
>       if (prev.reconciled) Future.successful(prev)
file: `server/src/main/scala/net/wiringbits/services/AiStatementExtractor.scala`
>   def bestOf(results: List[ExtractionResult]): Option[ExtractionResult] =
>     if (results.isEmpty) None
>     else
>       Some(
>         results
>           .find(_.reconciled)
>           .getOrElse(results.minBy(_.residual.getOrElse(BigDecimal(Long.MaxValue))))
>       )

### 2. technique: LLM output is verified by the document's own arithmetic (running-balance chain, or opening plus sum equals closing within 0.01, both sign conventions); the failure message becomes retry feedback
file: `server/src/main/scala/net/wiringbits/services/AiStatementExtractor.scala`
>   private val Tolerance = BigDecimal("0.01")
file: `server/src/main/scala/net/wiringbits/services/AiStatementExtractor.scala`
>             // Accept either balance-sign convention (debit: c-o; credit/owed: o-c).
>             val missing = List(sumAll - (c - o), sumAll - (o - c)).minBy(_.abs)
>             if (missing.abs < Tolerance) (true, None, Some(missing.abs))
file: `server/src/main/scala/net/wiringbits/services/AiStatementExtractor.scala`
>                   s"Transactions sum to $sumAll but the balance changes by ±${(c - o).abs} — off by ${missing.abs}."

### 3. technique: Verifier-feedback retry: a non-reconciling or unparseable result is retried with the failure text injected as a "Correction" section, up to 3 attempts, stopping early if the same failure repeats
file: `server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala`
>   private val MaxAttempts = 3
file: `server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala`
>             if (attemptNo >= MaxAttempts || prevFailure.contains(failure)) {
file: `server/src/main/scala/net/wiringbits/apis/RealBedrockClient.scala`
>        |## Correction
>        |A previous attempt was rejected: $f
>        |Re-extract the FULL statement carefully and return ONLY the corrected, complete JSON. Common causes: a
>        |transaction is missing or duplicated, a foreign-currency settled amount / commission line is misread, or the
>        |output was not valid JSON.

### 4. technique: Paid model calls are cached in a database keyed by sha256 of model id, feedback and input text, so re-runs and eval re-runs never re-call the model
file: `server/src/main/scala/net/wiringbits/services/StatementExtractionService.scala`
>     val key = sha256Hex(s"${bedrockConfig.statementModelId}\u0000${feedback.getOrElse("")}\u0000$text")
>     textractCache.find(sha256 = key, apiType = BedrockType).flatMap {
file: `server/src/main/scala/net/wiringbits/scripts/StatementPipelineEval.scala`
>   * Needs real AWS (Bedrock + Textract + BDA), the S3 bucket, and a Postgres with the textract_cache table. On a re-run
>   * everything is served from that cache, so EVAL_SKIP_UPLOAD=1 lets it avoid S3 entirely. Driven by env vars:

### 5. technique: A response that stopped on MAX_TOKENS is raised as an error instead of parsed as truncated JSON; extraction runs at temperature 0
file: `server/src/main/scala/net/wiringbits/apis/RealBedrockClient.scala`
>       .inferenceConfig(
>         InferenceConfiguration.builder().maxTokens(config.statementMaxTokens).temperature(0.0f).build()
>       )
file: `server/src/main/scala/net/wiringbits/apis/RealBedrockClient.scala`
>       if (response.stopReason() == StopReason.MAX_TOKENS)
>         throw new RuntimeException(
>           s"Bedrock response was truncated at the ${config.statementMaxTokens}-token limit " +

### 6. technique: Extraction eval harness: seeded synthetic statements rendered with ground-truth JSON from one transaction list, the real pipeline writes parses with which rung produced them, and a scorer compares rows by position with word-inclusion for descriptions
file: `tools/README.md`
> `gen_test_statements.py` generates synthetic bank statements for testing statement
> extraction. No PII — invented bank names, cardholders and merchants, in Spanish and
> English. For each statement it writes a printable HTML document and the ground-truth
> JSON the extractor must reproduce, both rendered from one canonical transaction list
> so they always agree.
file: `tools/score.py`
>   - description INCLUSION at position i: fraction of the fixture description's
>     words present in the parse (extra words like a city are not penalised)
file: `tools/README.md`
> | `debit_account` | debit | Signed amounts with a running balance; dates with **no year** (the year is only in the period header). |

### 7. technique: Coding-agent flow: plan, then per task implement plus review-and-fix by scoped reviewer agents on Sonnet, then a whole-run review loop capped at 5 fix turns, then one full test suite run
file: `claude/implement.sc`
>   val openFindings = stage("Final review"):
>     reviewAndFixLoop(
>       coderSession = finalFixer,
>       reviewers = allReviewers(claude.sonnet),
>       task = Task(Title("The whole planned change"), plan.brief),
>       diff = ReviewDiff.WholeRun,
>       checks = List(CommitMessageCheck()),
>       maxFixTurns = 5,
>       priorOpenFindings = taskOpenFindings.flatMap(_.findings)
>     )
file: `claude/README.md`
> Reviewers run on `claude.sonnet` (each scope is tiny); the coder/fixer uses the
> default coding agent.

### 8. technique: Each review rule is a markdown file whose body is the reviewer's system prompt and whose `files:` regex decides whether that reviewer fires on a diff; each rule lists what NOT to flag
file: `claude/README.md`
> Orca auto-discovers every `.md` in `.orca/reviewers/` (plus a user-global dir)
> and `allReviewers(...)` includes them. Each file is frontmatter + a body that
> becomes the reviewer's system prompt:
file: `.orca/reviewers/test-isolation.md`
> files: server/src/test/scala
file: `.orca/reviewers/feature-parity.md`
> Not: a concept that genuinely has a single surface; a surface where the behavior
> does not apply (but say so, don't leave it silent); pure refactors that change no
> behavior; or an omission already called out in the PR description or a comment.

### 9. technique: The implementer is told to run only targeted tests per task; the full suite runs once after reviews converge, by the fixer session so it can fix failures
file: `claude/implement.sc`
>        |While implementing a task, verify with TARGETED tests only: run
>        |`sbt "testOnly *TheSpec"` for the specs you touch, or `CI=true sbt
>        |Test/compile` to typecheck. Do NOT run the whole `sbt test` suite during a
>        |task — a final stage runs it once after the reviews converge.""".stripMargin

### 10. technique: A deterministic check sits beside LLM reviewers and feeds the same fixer; it flags commit messages that leak the agent session link or reference the conversation, and drops rules that produced unfixable findings
file: `claude/orca-checks.scala`
> /** Deterministic gate over the commit messages this branch adds. Reviewers only
>   * ever see the code diff, so commit rules live here: a `ReviewCheck`'s findings
>   * go to the fixer like a reviewer's, and the fixer (full tools) can reword the
>   * offending commit.
file: `claude/orca-checks.scala`
>   * auto-generated and can't be amended, so body/length rules only produced
>   * unfixable findings.)
file: `claude/orca-checks.scala`
>     val conversationMarkers = List(
>       "as requested",
>       "as you asked",

### 11. technique: Each agent feature run gets its own git worktree keyed by prompt hash so runs go in parallel; a post-checkout hook copies build output into new worktrees to avoid cold builds
file: `claude/implement.sc`
> flow(OrcaArgs(args).copy(target = RunTarget.Worktree)):
file: `claude/hooks/post-checkout`
> # Warm a new git worktree's build cache. On `git worktree add` (which runs a
> # checkout), copy every target/ dir from the MAIN checkout into the new worktree
> # so the first sbt build is incremental, not cold.

### 12. technique: A cheap classifier answers document type and prompt-injection suspicion before expensive models run; the type rejects wrong documents, the injection flag is logged as advisory only
file: `server/src/main/scala/net/wiringbits/services/DocumentClassifier.scala`
> /** Classifies a document from its cheap local text with two JEV choice questions: its type, and whether the text looks
>   * like a prompt-injection attempt. Callers use the type to reject wrong documents before running the expensive models;
>   * the injection flag is an advisory signal only, it never blocks a document.
>   */

### 13. finding: The per-row LLM categorization engine was throttled (429) by a non-adjustable 20 req/min cross-region quota and replaced by an engine that skips rows resolved by user history and calls once per distinct description
file: `server/src/main/scala/net/wiringbits/services/StatementSuggestionsService.scala`
>   * This was the prior suggestions engine. On the `eu.` cross-region inference profile it is throttled by the
>   * non-adjustable 20 req/min "Cross-region model inference requests per minute for Amazon Nova Lite" quota
>   * (ThrottlingException 429 on the per-row calls). `JevStatementSuggestionsService` is now the active engine; this one
>   * is kept, unwired, for reference and as a fallback.
file: `server/src/main/scala/net/wiringbits/services/JevStatementSuggestionsService.scala`
>   * category gets that category without a JEV call. The other rows are grouped by normalized description and each
>   * distinct description is resolved once, one after another: JEV picks a category, then, when that category has
limits: none stated (an operational observation for Amazon Nova Lite on the `eu.` cross-region profile; no load figures or comparison given).

### 14. instance: Agent instructions forbid acting on questions, hacky workarounds and fabricated defaults: questions get prose, missing data must fail loudly (unmeasured)
file: `CLAUDE.md`
> **Questions are not implementation requests.** If the user asks "isn't there a component for this?", "why did you do X?", or "what do you think?", respond in prose. Only write code after an explicit instruction to proceed.
file: `CLAUDE.md`
> **No silent defaults for missing data.** When a parser or importer cannot determine a required value (year, currency, amount, etc.), it must fail loudly — throw an exception or return a `Left` — so the record is marked `Unsupported` rather than stored with a guessed value. Never fall back to `LocalDate.now()`, a hardcoded year, or any fabricated default without explicit user approval. Bad data in the ledger is worse than a failed import.

### 15. instance: A reviewer catches agent changes applied to one code path but not its sibling paths for the same concept, unless the omission is stated (unmeasured)
file: `.orca/reviewers/feature-parity.md`
> Flag a capability extended in one place (an action, endpoint, page, resolver, or
> handler) when a parallel place handling the same concept was not updated to
> match. Look beyond the diff for the sibling — search for other functions that
> resolve, dispatch on, or render the same type/concept. The fix is to apply the
> change to every such surface, **or** to state explicitly — in a code comment or
> the PR description — which surface is left out and why.
