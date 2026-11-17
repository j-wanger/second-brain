---
name: Answers that code reads go through a typed tool call
aliases: [verdict as a tool call, structured output over parsed prose]
kind: pattern
parent: deterministic-baseline-first
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
---
When code consumes an agent's answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure.

## Implementations
- notes/items/claude-com-blog-seeing-like-an-agent.md: a markdown question format failed often; a dedicated question tool with structured fields worked (unmeasured)
- notes/items/gh-umputun-revmux.md: revmux reads only the schema-flag output object; without a flag, a JSON-only contract and the first decodable object (unmeasured)
- notes/items/gh-jkeskikangas-pi-verified-goal.md: the verdict parser counts a rejection line anywhere, so a prose mention blocks (the case to avoid)
- notes/items/gh-nicobailon-pi-subagents.md: the acceptance-report parser canonicalizes synonyms and snake_case, which makes "the report was valid" fuzzy; the note keeps its own checker strict (the case to avoid)
- bound: notes/items/gh-tintinweb-pi-subagents.md: structured output is a tool whose input schema is the caller's, but the platform cannot force the call, so it relies on validation errors and one retry prompt
- notes/items/gh-mattpocock-sandcastle.md: answers come as the last tagged block in stdout, validated strictly against a schema (the text route, hardened; unmeasured)
- notes/items/arxiv-org-abs-2608-09290.md: the filter must call one of two tools, analysis field first; the order is called load-bearing (unmeasured)
- notes/items/gh-alibaba-aacr-bench.md: the channel with more findings wins over parsed stdout, rewarding the noisier one (the case to avoid)
- +8 more like these: notes/items/arxiv-org-abs-2610-33389.md; notes/items/boundaryml-com-blog-schema-aligned-parsing.md (the text route, hardened: refuse only when two locations name different allowed values); notes/items/alignment-openai-com-scaling-code-verification.md (strict verdict schema in a plugin; core parses free text); notes/items/gh-tintinweb-pi-subagents.md (schema-less children get a text-only plea; avoid, unmeasured); notes/items/gh-alibaba-open-code-review.md (two exclusive verdict tools); notes/items/gh-omnara-ai-omnara.md; notes/items/gh-kyy-logs-code-review-gate-skill.md; notes/items/gh-kbwo-ccmanager.md (state read by scraping rendered text; avoid, unmeasured)
- notes/items/nodejs-org-api-test-html.md: the Node docs say reporter text should not be relied on programmatically; programs read the structured test event stream instead
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: where the report format is controlled, require structured claims (a claim line plus the command or event behind it), not a prose claim finder (inferred)
- notes/items/gh-bekirefeoglu-proof-of-green.md: a regex catalogue of test runners and a 533-line shell-edit parser are an arms race; a harness pinning a few commands avoids parsing (inferred)
- notes/items/gh-mariomagdy-foreman.md: workers end with a fixed STATUS text line parsed by regex, the text format this idea replaces (the contrasting case; no failure reported; unmeasured)
- notes/items/gh-mariomagdy-foreman.md: reviewer verdicts reach code through a field holding a model's reading of the report, not a parse of it (the case to avoid; unmeasured)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: notes between agents carry parseable sentinel markers in text for code to find, the text-format route this idea warns about (unmeasured)
- notes/items/gh-wanshuiyin-auto-claude-code-research-in-sleep.md: the verdict parse demands exactly one anchored Score: line and one Verdict: line and fails closed otherwise, the weaker text-grammar form
- notes/items/gh-yujunzhou-tellonce.md: a regex scan of reply prose, called unstable, was replaced by a structured check (unmeasured)
- notes/items/arxiv-org-abs-2403-17134.md: RepairAgent switches phase by string-matching fixed tool-result text, so a changed result string silently breaks the state switch (the case to avoid, design judgement)
- notes/items/gh-humanlayer-12-factor-agents.md: one function returns a typed union keyed by intent and ordinary code decides what to run (unmeasured)
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc's adversarial review returns a strict JSON schema: verdict approve or needs-attention, findings with severity, file, line range, confidence and recommendation, no additional properties
- notes/items/anthropic-com-engineering-managed-agents.md: every run ends with a typed stop_reason, and every outcome check with an enum (satisfied, needs_revision, max_iterations_reached, failed, interrupted), never a parsed sentence (unmeasured)
- notes/items/gh-smtg-ai-claude-squad.md: Claude Squad reads agent state by scraping the terminal and sends prompts as keystrokes with a 100 ms sleep; the note prefers the agent's RPC mode (the case to avoid, unmeasured)
- notes/items/gh-langchain-ai-agent-inbox.md: a paused agent declares which decisions it allows (accept, edit, respond, ignore) and the human returns one typed {type, args} record the agent branches on (unmeasured)
- notes/items/gh-langchain-ai-agent-inbox.md: agent-inbox guesses among several payload shapes and degrades silently, and turns every edited argument into a string the agent must re-parse; reject unknown shapes and keep JSON types instead (the case to avoid)
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG runs model-written rg commands with shell=True (the case to avoid); the note builds the rg argument list from model-chosen keywords only, as the paper's distilled variant does
- notes/items/gh-hamelsmu-claude-review-loop.md: rather than parsing one verdict word out of review prose, have the reviewer write its verdict as its own one-field file (the note's inference; enforcing the shape unverified)
- sources/repos/ANative-Lab__EvoAgentX.md: EvoAgentX uses native structured tool calls where the provider supports them and otherwise parses a textual tool_call block from the reply (unmeasured)
- sources/repos/BoundaryML__baml.md: each prompt is a typed function whose return type is rendered into the prompt and parsed back from free text, so it works without native tool calls (the text route, hardened; unmeasured)
- bound: sources/repos/BoundaryML__baml.md: constrained decoding with no escape hatch makes the model fill the schema even when the input is wrong or its answer does not fit, trading visible parse errors for hidden quality errors (unmeasured)

## History
- 2026-11-16 f5: created from evidence/answer-through-typed-tool (b5), which verifier b5 judged a general claim stored as a technique under an unrelated idea; placed under deterministic-baseline-first (code reads typed fields, no parsing judgment) with a weak hub fit
- 2026-11-16 b8: refined with revmux; statement unchanged
- 2026-11-16 b11: done-signal-never-read attached from Tokenomics; statement unchanged
- 2026-11-16 b12: poka-yoke-tool-arguments (technique) attached; statement unchanged
- 2026-11-16 b14: refined with pi-verified-goal; statement unchanged
- 2026-11-16 b14: refined with pi-subagents; statement unchanged
- 2026-11-16 b14: every-item-answered-check (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b15: bounded with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 f-b15: the no-schema answer-only text block split out of the tintinweb bound into its own case-to-avoid line (verifier b15: a text instruction is the route the idea warns against, not a condition where typed tools fail); statement unchanged
- 2026-11-16 b22: strict-parse-error-carries-session (technique) attached from Sandcastle; statement unchanged
- 2026-11-16 b23: proposal-schema-with-evidence-ids (technique) attached from RSI-Flow; statement unchanged
- 2026-11-16 f-b22: strict-parse-error-carries-session (technique) detached and replaced by an Implementations line marking it the text route hardened by strict validation (verifier b22, log 2712); statement unchanged
- 2026-11-16 b25: edit-format-raised-patch-apply (evidence+) attached from SWT-Bench; statement unchanged
- 2026-11-16 b28: finding-tool-rejects-out-of-scope (technique) attached; statement unchanged
- 2026-11-16 b28: harness-builds-the-command (technique) attached; statement unchanged
- 2026-11-16 f-b25: edit-format-raised-patch-apply detached (verifier b25, log 3173): SWT-Bench compares two text formats, so it does not test typed tool calls; moved to deterministic-baseline-first; statement unchanged
- 2026-11-16 b32: refined with OpenAI's code-verification post; statement unchanged
- 2026-11-16 b32: json-mode-skipped-reasoning, schema-in-prompt-cut-math-scores and parse-failures-not-the-format-gap (evidence-), json-fine-on-classification and structured-output-rerun-equal-or-better (evidence+), answer-in-prose-then-convert (technique) attached from "Let Me Speak Freely?"; statement unchanged
- 2026-11-16 b33: refined with OpenCodeReview (revmux gloss shortened for room); statement unchanged
- 2026-11-16 b34: Implementations line from OneCodeReviewBench; statement unchanged
- 2026-11-16 b34: Implementations line from the schema-aligned parsing study; the list passed 8 lines, so the OneCodeReviewBench line joined the overflow count; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b36: refined with AACR-Bench; bind-run-ids-outside-tool-args and one-report-call-per-finding (technique) attached; two older glosses shortened for room, wording only; statement unchanged
- 2026-11-16 b36: refined with the ocr repo (counted line); decision-first-schema-locked-choice (evidence+) attached; statement unchanged
- 2026-11-16 b36: verdict-parser-grew-per-format (evidence+) and verdict-record-rules (technique) attached from gh-aw; statement unchanged
- 2026-11-16 b37: refined with ccmanager (counted line); screen-scrape-state-detector-churned (evidence+) attached; statement unchanged
- 2026-11-16 b37: refined with code-review-gate-skill (counted line); empty-findings-list-is-pass already holds the related technique; statement unchanged
- 2026-11-16 b37: refined with Omnara (counted line); fixed-index-approval-form (technique) attached; statement unchanged
- 2026-11-16 b38: regex-severity-parser-broke-twice (evidence+) attached from shepherd-pr; statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 f-b34: boundaryml counted entry labelled 'the text route, hardened' like the sandcastle line (verifier b34, log 4564: a lenient text-parsing rule is the alternative route, not an unmarked implementation); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: structured-output-tool-failed-healthy-reviews (evidence-) attached from the KiroCrew post; statement unchanged
- 2026-11-16 b39: verifier-runs-gave-no-verdict and strict-schema-cut-finder-recall (evidence-) and verdict-read-path-recorded (technique) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b39: refined with the pi post; validate-tool-args-return-errors (technique) attached; statement unchanged
- 2026-11-16 b39: refined with the Node.js test runner docs; statement unchanged
- 2026-11-16 b40: typed-versioned-record-names (technique) attached from Radicle's protocol guide; statement unchanged
- 2026-11-16 f-b37: ccmanager counted entry marked the case to avoid, state read by scraping rendered text (verifier b37, log 5010); the needs-owner transition hook is no longer folded into this idea, logged as a store_gap; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: evidence attached from the Claude Code hooks reference; statement unchanged
- 2026-11-16 b44: refined with agent-trace-integrity; regex-claim-finder-half-recall (evidence+) attached; statement unchanged
- 2026-11-16 b44: refined with proof-of-green; statement unchanged
- 2026-11-16 b46: refined with foreman; statement unchanged
- 2026-11-16 b46: refined with foreman (reviewer verdict field); statement unchanged
- 2026-11-16 f-b39: line from mariozechner-at-posts-2025-11-30-pi-coding-agent.md removed (verifier b39, log 5504): pi has no verdict tool; the proposal is the note author's for a project, already an applies line; statement unchanged
- 2026-11-16 b48: overlaps relation to separate-solving-from-formatting (Aider architect post); statement unchanged
- 2026-11-16 f-b46: foreman STATUS line marked the contrasting case (verifier b46, log 6674): a regex-parsed status line is the text format the idea replaces; statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 f-b47: refined with auto-claude-code-research-in-sleep (verifier b47, log 7040: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with tellonce (verifier b47, log 7053: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b48: overlaps relation to separate-solving-from-formatting removed (verifier b48, log 7215: rival node dropped); architect-editor-split-raised-edit-scores (evidence+) and editor-sees-only-plan-and-files (technique) moved here from it; statement unchanged
- 2026-11-16 m-b51: edit-helper-cut-format-errors and view-edit-helpers-cut-cost-raised-resolve (evidence+) moved from the dropped separate-solving-from-formatting (b51 lane attached them after the f-b48 drop); statement unchanged
- 2026-11-16 b58: refined with RepairAgent; statement unchanged
- 2026-11-16 b60: refined with 12-Factor Agents; statement unchanged
- 2026-11-16 b64: refined with Anthropic's Managed Agents post; statement unchanged
- 2026-11-16 b69: refined with Claude Squad; statement unchanged
- 2026-11-17 b72: typed-approval-subject (technique) attached from the Agent Client Protocol spec; statement unchanged
- 2026-11-17 b72: refined with agent-inbox; statement unchanged
- 2026-11-17 b72: refined with agent-inbox; statement unchanged
- 2026-11-17 b80: refined with GrepRAG; statement unchanged
- 2026-11-17 b81: strict-bracket-line-no-crashes (evidence-) attached from the progressive-disclosure skills report; statement unchanged and no rewording proposed, since the zero count is inferred, not reported
- 2026-11-17 b82: refined with claude-review-loop; statement unchanged
- 2026-11-17 b86: refined with EvoAgentX's context manager; statement unchanged
- 2026-11-17 b90: refined with the BAML repo; statement unchanged
- 2026-11-17 b90: bound from the BAML structured-outputs post; statement unchanged
