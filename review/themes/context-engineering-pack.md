# Pack for theme "Context engineering" (context-engineering)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### edit-upstream-text-only-at-exact-anchors
Statement: When code edits text that another component owns and may reword, such as a harness's system prompt, locate each cut by exact wording. If the wording is not found, leave the text intact and report it rather than guess.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[anchor-or-leave-intact]] To cut sections from another tool's prompt, find each by exact start and end strings; if either is missing, skip the cut, fall back to the least invasive mode, and report which section was not found, rather than guessing boundaries.
- technique: [[suppress-timer-by-callback-anchor]] To disable one background model call in a closed, compiled agent, wrap the global setTimeout, match each callback's source text against anchor strings, and return an inert never-firing handle. A miss passes through silently, so check the effect.

## Hub agent-misuses-its-tools
Problem: An agent picks the wrong tool, passes malformed arguments, floods its context with tool output, or misreads what the output says.

### keep-own-reasoning-in-turn-history
Statement: When a reasoning model works over several turns, send its earlier reasoning back in the history where its format expects it. History stripped of that reasoning can break the model's later tool calls.
Kind: principle; parent: None; also hubs: []
Relations: overlaps share-full-traces-between-agents
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[carried-reasoning-claimed-as-own]] Prior reasoning sent in an assistant turn taught one model to emit thinking tags in answers; carried in a user message instead, the model could not tell who wrote it and claimed it as its own when asked.
- for: [[dropped-reasoning-broke-tool-format]] When earlier reasoning was dropped from multi-turn tool history, gpt-oss-20b ended 8 of 30 runs in server errors, and 17 of the other 22 emitted tool names with format tokens; none did on the first turn (0/22).
- for: [[stripping-old-reasoning-broke-runs]] A pruning variant that removed the agent's reasoning from old messages but kept tool outputs failed both test instances (0/2), turning a resolved instance into a patch with 590 pass-to-pass regressions.
- technique: [[replayed-reasoning-token-delta]] To learn whether a provider reads reasoning replayed from earlier turns, compare prompt_tokens against a no-reasoning request with every other byte identical, plus a canary word. A 200 OK shows only that the field was accepted.

### remove-false-cue-before-adding-instruction
Statement: When nothing measures how a wording change in model-facing text alters behaviour, prefer removing a false cue to adding an instruction. Removal cannot induce new behaviour; an added instruction can.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from check-a-setting-by-its-effect
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### represent-prompt-data-for-the-model
Statement: Data and schemas placed in a prompt are written for the model, not copied from the code: small integer IDs for UUIDs, plain words for types. Compact formats trade tokens against accuracy by model and data shape; measure both.
Kind: tradeoff; parent: None; also hubs: ['context-budget']
Relations: overlaps tool-interface-is-context
Evidence: 4 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[tab-delimited-rule-store-cut-tokens]] Rendering a learned-rule store as tab-delimited text with internal metadata dropped, instead of markdown, gave 16-62% token savings; accuracy was not reported.
- for: [[type-definitions-beat-json-schema]] A TypeScript-like type definition of the output schema instead of JSON Schema cut the schema from 56 to 14 tokens; Llama2 7B gave the wrong output type 6% of the time with JSON Schema, 0% with type definitions (100 tests).
- for: [[usage-lines-cheapest-command-format]] For one real CLI's command set, token cost relative to plain usage lines was 1.5× as a markdown table, 1.6× as TypeScript types, 2.8× as JSON Schema and 4.7× as OpenAPI.
- technique: [[check-compaction-in-tokens]] Write tool output with field names once in a table header. Apply a further abbreviation only if the whole render saves at least 64 bytes and 15%, and a tokenizer proxy shows tokens did not rise.

### tool-interface-is-context
Statement: A tool's name, description, parameters, output and error text are context the agent reads, not an API for programmers. Design them for the agent and tune them by running agents on realistic held-out tasks and reading transcripts.
Kind: process; parent: None; also hubs: ['context-budget']
Relations: overlaps controlled-language-for-agent-read-text; overlaps represent-prompt-data-for-the-model; overlaps tool-output-states-its-limits; overlaps agent-writes-programs-over-tools; borrows_from holdout-matches-the-claim
Evidence: 54 findings for, 3 against, 84 techniques; Implementations lines: 70
- against: [[bash-only-agent-matched-aci]] The team that showed a custom agent interface beating shell-only tools in 2024 moved to a bash-only agent of about 100 lines, which they say matches the full interface's performance.
- against: [[fresh-consumer-design-small-gain]] Designing a library against fresh consumer subagents gained 2.3 points, lost 0.9 on correctness and nearly doubled design cost; it was never ablated.
- against: [[richer-tool-metadata-under-a-point]] In routing over a large tool catalog, richer tool metadata improved tool-level routing by under 1 point.
- for: [[aci-beat-shell-only]] On 300 SWE-bench Lite tasks with one model, an interface designed for the agent resolved 18.0% against 11.0% for a shell-only agent; removing its demonstration gave 16.3%.
- for: [[agent-refined-tools-beat-hand-written]] Tools an agent refined from evaluation transcripts beat human-written tools on held-out sets, for two internal tool servers.
- for: [[all-caps-tool-push-death-spiral]] Soft wording got little use of an offered tool; all-caps wording got over 90% use but agents retried a broken tool until context ran out, scoring 0 where the baseline scored 1.
- technique: [[action-reply-echoes-code]] Echo, in each action's reply, the equivalent canonical code for the operation, so the agent sees exactly what it caused and the code can be reused as a test step.
- technique: [[action-returns-snapshot-diff]] After an action, return a diff of the before and after snapshots as text lines, and a pixel-mismatch percentage for screenshots, so the agent sees what changed without rereading the page.
- technique: [[address-elements-by-snapshot-uid]] Build a text accessibility-tree snapshot that gives each node a uid keyed on loader and node id, and have the agent act by uid rather than CSS selector; a uid goes stale after navigation, when the loader id changes.

## Hub context-budget
Problem: When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

### keep-loaded-context-small (SIGNED)
Statement: Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 202 findings for, 69 against, 292 techniques; Implementations lines: 99
- against: [[added-prompt-test-sometimes-broke-answer]] Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.
- against: [[agent-search-lead-was-photo-captions]] Six of Pi's seven wins over full context came from photo turns whose captions the other methods lacked; on the 88 non-photo questions Pi scored 100% and the others 99%.
- against: [[always-loaded-preferences-failed-gate]] Loading a standing-preferences page into every session instead of retrieving it gave +4.6 points on one model but -2.4 on another, whose instruction following fell from 91.1% to 85.7%, failing the preregistered gate.
- against: [[below-hot-set-tool-cuts-hurt]] Below the hot tool set, an 8-tool surface used 41,202 tokens but scored 3/5, and deferring every tool behind two meta-tools scored 2/5: gpt-4o gave premature verdicts or spent turns rediscovering tools.
- for: [[action-preserving-compression-cut-tokens]] A compressor trained to preserve the agent's next action cut total tokens 33% on average across three models and raised pass@1 2.0 pp on 200 SWE-bench Verified tasks.
- for: [[added-prompt-test-sometimes-broke-answer]] Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.
- for: [[added-rules-decayed-most]] When rules were added during a conversation, accuracy dropped each time a new rule arrived, and turns that had to meet three rules started lowest.
- technique: [[abstract-state-summary-as-context]] Compress each observed page state into a 1-2 sentence abstract purpose, built from a screenshot plus the previous state's summary and action, and give later model calls that summary instead of the raw DOM.
- technique: [[adaptive-kept-item-count]] Keep all items when there are 8 or fewer; keep one per group when simhash finds 3 or fewer groups; otherwise cut at the knee of the unique-bigram curve, raising the count 20% when the kept subset is too redundant.
- technique: [[admit-context-by-whole-block]] Budget background context by whole block: protected blocks first, the rest spend what is left, and each omitted block is named in the prompt as a budget limit with how to read it, never slicing the joined prompt.
- cited by nana-pi/lane-builder-launch: met: The builder gets the preamble, the brief and a known-bug digest selected by the brief's terms, not the whole known-bug file.
- cited by nana-pi/session-start-context: partial: [moved from small-always-loaded-layer by consolidation; re-check] The frontier block carries only Next titles, blocking titles, ask counts and a checker summary under a 4,000-character cap, and points to HANDOFF.md for the rest.
- cited by nana-pi/project-templates: partial: [moved from small-always-loaded-layer by consolidation; re-check] Templates emit a lean root AGENTS.md with per-folder AGENTS.md, and start-file character budgets are checked.
- cited by second-brain/index-and-find: partial: Every resolver and extractor reads INDEX.md up front; nothing caps its size, and measure prints the word count with no limit or trend.
- cited by second-brain/ingest-agent: partial: The resolver reads INDEX.md up front and only candidate files after; INDEX is now 13,181 words.

### knowledge-moves-between-layers (SIGNED)
Statement: Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.
Kind: principle; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: 
Evidence: 2 findings for, 0 against, 7 techniques; Implementations lines: 13
- for: [[pointer-left-for-enforced-rule]] When a lint rule held a design rule, a one-line pointer to it in docs kept breaks at 0 of 48; dropping the pointer raised cost 13% and loop catches from 45 to 115. Author's own bench, unreplicated.
- for: [[wiki-plus-search-beat-search]] On a 420M-token corpus, a linked wiki plus search scored 61% against 53% for search alone; one legal wiki grew to 1.77 times its source.
- technique: [[debug-heavy-session-cues-doc-update]] At session start, score the last 3 session logs for debugging intensity (edit-build cycles x10, debug prompts x5, +30 past 5 builds, capped at 100); at 50 or more, prompt the agent to write lessons into the context docs.
- technique: [[late-reached-files-to-start]] Scan finished run traces for files or facts the agent reached only after wasted steps, using the step of first touch as a deterministic signal, and propose exposing them at start in the next variant.
- technique: [[proxy-resolved-retrieve-tool]] A proxy replaces each oversized tool-output block with a head and tail preview and a content-hash marker, caches the original, and injects a retrieve tool it answers itself; results under 1500 tokens and file reads stay whole.
- cited by second-brain/concept-atlas: partial: Ideas move up into sign-off and features cite them; nothing moves back down, and there is no disagree state to vote an idea down.

### learn-the-context-policy (SIGNED)
Statement: Every fixed context-management policy, such as compaction at a threshold or a fixed tool menu, fails on some task. Learn the policy instead, from runs: let the model edit its own context, or an outside controller choose what to load.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps persist-state-before-context-loss; contrasts agent-writable-state-is-attack-surface; supports raw-value-summary-key
Evidence: 24 findings for, 4 against, 13 techniques; Implementations lines: 11
- against: [[judge-relevance-compaction-failed-gate]] Against the default compaction, judge-scored relevance summaries were 4.7 times larger at the median (12,371 vs 2,567 tokens) and held 1 of 34 later re-read files whole; a bounded hybrid held 5 of 34. Neither shipped.
- against: [[learned-context-pays-after-six-tasks]] Savings from learned per-repo context were negative for the first few tasks in a repository and turned positive around task 6, so it needs a stream of tasks in one place.
- against: [[self-edited-context-results]] Self-edited context scored 59.4% on a deep-research benchmark, 11.4% relative over summary compaction with 21.5% fewer FLOPs at a 32K cap; on a terminal coding benchmark accuracy only tied, at 70% of the FLOPs.
- against: [[suffix-cache-reuse-throughput-drop]] Reusing cached spans after model context edits lowered serving throughput at concurrency 32, from 1.34 to 0.92 requests per second for Qwen3.6-27B, though it saved prefill compute at matched accuracy.
- for: [[compaction-vs-truncation-split-by-scenario]] Under context padding, safety violation was S1 56% padded, 0% compaction, 26% truncation; S2 70% padded, 54% compaction, 38% truncation. Compaction beat truncation on S1, truncation won on S2.
- for: [[context-management-lost-to-raw-once]] With one thinking model on SWE-bench Verified, masking old tool output scored 36.4% and model summaries 31.4%, both below keeping the raw history (40.4%), so trimming context was not free in every setup.
- for: [[context-management-variants-lowered-resolution]] With one 30B local model on the same 10 instances, every context-management arm resolved fewer than none (30%): aggressive pruning with new prompts 10%, observation masking with trimmed prompts 20%, with the original prompts 10%.
- technique: [[agent-truncates-middle-tool-outputs]] Give the agent a context_truncate tool that by default cuts the middle 80% of tool outputs, keeping early ones (task setup) and late ones (current step); each becomes a stub with id and size, readable back by id.
- technique: [[classify-units-before-summarizing]] At compaction, a classifier scores each old history unit, with a tool call and its result scored separately; units at or above 0.5 go to the summarizer and the rest stay as labelled retained history.
- technique: [[compaction-nudge-sized-from-recent-outputs]] Nudge the agent to compact when headroom drops under the larger of 10% of the limit and 2x the largest of the last 3 outputs, capped at half the limit, so one large output cannot skip the nudge.

### persist-state-before-context-loss (SIGNED)
Statement: Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.
Kind: principle; parent: None; also hubs: []
Relations: contrasts capture-now-organize-later; supports knowledge-moves-between-layers; overlaps learn-the-context-policy
Evidence: 55 findings for, 7 against, 86 techniques; Implementations lines: 65
- against: [[cheap-baselines-closed-compaction-gap]] Type-blind facility-location selection kept 0.9926 of constraints at ratio 0.5 but 0.4339 at 0.1. A token compressor plus regex re-insertion of lost constraints kept 0.825, 0.647 and 0.598 at ratios 0.5, 0.25 and 0.1, against 0.547, 0.178 and 0.018 alone.
- against: [[constraint-text-loss-no-violations]] Although compaction dropped most constraint text, behavioural violations were zero in all 90 runs: tasks were 4 to 7 steps and constrained actions mostly happened before compaction, so lost text need not change behaviour.
- against: [[declarative-rules-escaped-form-classifiers]] On 50 rules in several phrasings, declarative recall was 0.0 for a regex classifier, 0.62 for a small model and 0.52 for a cascade; a prompt rating how unsafe removing the item would be reached 0.9.
- against: [[declarative-share-of-safety-text]] Rules phrased as facts, with no imperative marker, made up about 50% of openFDA safety text and 61% of LegalBench safety clauses; a regex detector reaches about 0.89 F1 only on explicit constraints.
- for: [[anti-cheating-rules-lost-per-compaction]] Of 3 anti-cheating rules given in the conversation, the first summary dropped about 0.9 on average, rising to about 2.4 by the 15th compaction; per-compaction loss differed by model, 2.73, 1.76 and 0.51.
- for: [[aside-rules-lost-in-compaction]] In the hardest cell of a compaction stress probe, none of the rules stated as a mid-conversation aside survived one compaction.
- for: [[commitments-store-recovered-faithfulness]] An external store of request-grounded commitments and code signatures, briefed each turn, recovered 90% of the one-shot gap on Claude Code (MCF 2.718 to 3.000); on Codex, semantic gain was nil but reuse improved on 15 of 19 papers.
- technique: [[ack-log-only-at-effect-barriers]] Pipeline writes to the durable log and wait for acknowledgements only at barriers, before an effect that must not run twice or before giving up the session; a driver whose oldest unacknowledged write passes 5000 ms demotes itself.
- technique: [[agreement-held-by-next-actions]] Score each agreement twice after compaction: is it present in the summary, and did the agent's next actions (its tool calls) keep it? Only the second counts as held.
- technique: [[anchored-incremental-summary]] Summarize at compaction into fixed sections (intent, key decisions, artifacts, current state, next steps, open questions) and feed the previous summary back as an anchor to update in place, avoiding summary-of-summary decay.
- cited by second-brain/ingest-agent: met: Files and log lines are written after each source, so an interrupted lane leaves a usable store; lint --batch fails a planned source with no log line.

### assemble-one-shot-prompt-by-part
Statement: For a single generation call, build the prompt from separate parts, such as the code being written, what it depends on and retrieved snippets, and decide each part's content and budget on its own.
Kind: principle; parent: None; also hubs: []
Relations: contrasts keep-loaded-context-small
Evidence: 0 findings for, 0 against, 9 techniques; Implementations lines: 3
- technique: [[bounded-repair-prompt-false-positives-left]] Hand scanner findings to a repair agent grouped by file, at most 12 files and 6 findings each, errors first, with 3 lines of code around each; require the smallest change, and have suspected false positives left alone and reported.
- technique: [[focal-context-by-dependency-analysis]] Assemble a test generator's context by static analysis: the focal method's source, its class's fields and constructors, only the same-class methods it invokes, and dependency classes followed to a set depth.
- technique: [[greedy-snippet-fill-by-source-priority]] Fill an autocomplete prompt's token budget greedily from snippet sources in priority order (clipboard, recent files, visited and edited ranges, git diff, then import snippets), skipping snippets already in the cursor window and files already added.

### instruction-position-in-long-prompt
Statement: Where an instruction sits in a long prompt changes whether a model follows it. An addition appended after long reference text can be ignored; place it with the instructions, before that text.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

### measure-effective-context-length
Statement: A model's effective context length is the largest assembled context at which it still meets a reliability threshold on a defined workload. It belongs to the model, its configuration, the workload and the threshold, not the advertised window.
Kind: principle; parent: None; also hubs: []
Relations: supports keep-loaded-context-small
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[context-strata-of-same-tasks]] To find a model's effective context length, run strata of context size that hold the same task families, ideally the same tasks with controlled context additions, so the effect of length is separated from a change in task difficulty.

### one-fullness-measure-for-context-actions
Statement: Every mechanism that reacts to context fullness, such as tool-output truncation and compaction, reads one shared measure. Measured separately they disagree: tool output gets cut while compaction never fires, and the agent stalls.
Kind: principle; parent: None; also hubs: []
Relations: supports persist-state-before-context-loss
Evidence: 4 findings for, 0 against, 4 techniques; Implementations lines: 2
- for: [[read-output-tokens-per-line]] Across 739 whole-file reads in 149 transcripts, read output with line-number prefixes ran a median 13.5 tokens per line, so a 4,000-token threshold is about 300 lines; a chars/4 estimate gave 12.2 tokens per line.
- for: [[split-fullness-measures-dead-zone]] When tool-output truncation and compaction read different fullness estimates, the compaction estimate under-counted: from about 80 to 100% full the model got truncated tool output but compaction never fired, and it flailed for about 20 turns until idle.
- for: [[truncation-zeroed-before-compaction]] A tool-output budget hit zero at about 70% context fullness while compaction waited for 80%; in that band every tool result, including spawn handles, became a placeholder, and coordinators stalled indefinitely.
- technique: [[calibrate-token-estimates-on-gated-content]] A generic characters-per-token rule miscounts structured output such as numbered file reads. Measure tokens per unit on real samples of the content a threshold will gate before setting it.
- technique: [[clip-by-measured-chars-per-token]] Cap extra context files at a token budget (20000 by default); on overflow, count the text's own tokens, derive its characters-per-token ratio, cut to 0.9 of the characters that ratio allows, and mark the text truncated.
- technique: [[context-fill-from-last-call]] Measure how full the context window is as the input side of the last model call, cache reads and writes included, never a turn or session total, which sums every request.

### pull-status-not-pushed-nudges
Statement: Applied to runtime status such as time left and hardware use: give the agent a tool it calls when it wants it, rather than pushing reminders at fixed intervals. In one study the pulled tool helped and fixed pushes hurt.
Kind: pattern; parent: memory-timing-schedule; also hubs: []
Relations: contrasts state-budget-standing-each-cycle; supports scaffolding-expires-with-the-model
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[pushed-time-nudges-lowered-score]] Pushing time nudges at 25/50/75/90% of the budget lowered score from 69.30 to 63.85 percentile; significance was not visible.
- for: [[status-tool-removal-cut-medals]] Removing the system-status and jobs tools together cut medal rate from 59.4% to 50.6% (+8.9 points, CI [+1.7, +15.9]); removing jobs alone changed nothing significant, so the status tool carries it (inferred).

### reset-context-to-break-fixation
Statement: Applied to a run fixated on a hypothesis or subtask past its use: clear the context and restart from a short note, keeping the environment. Compaction does not cure this; it keeps the in-progress work driving the fixation.
Kind: pattern; parent: persist-state-before-context-loss; also hubs: []
Relations: contrasts learn-the-context-policy
Evidence: 3 findings for, 0 against, 4 techniques; Implementations lines: 5
- for: [[developers-restart-rather-than-redirect]] Interviewed developers rarely watched agent runs live; they used run length or turn count as drift cues, and since redirecting a drifting agent mid-run rarely worked, they stopped it, fixed the prompt and restarted.
- for: [[forgetting-search-state-beat-parallel]] Periodically discarding search state while keeping the best candidate scored up to 15% above parallel agents and up to 39% above a single agent.
- for: [[wrong-path-runs-as-long]] On SWE-bench Verified, failed runs that never found the right file were no shorter than failed runs that found it: the agent spent as long on a wrong path as on a right one.
- technique: [[fix-loop-escalates-to-fresh-stronger]] In a review-fix loop, rounds 1-3 resume the same implementer and rounds 4-5 use a fresh one on a stronger model; each round re-reviews only the fix diff, marking each finding ADDRESSED or NOT ADDRESSED.
- technique: [[handoff-by-working-tree-and-note]] Restart the next model with only the system prompt, the task and a fixed line: "A previous agent worked on this task. Any file changes it made are still in the working tree. Continue solving the task."
- technique: [[reset-with-structured-handoff]] Instead of compacting in place, end the session and start a fresh agent from a structured handoff of the work so far.

### shortened-context-keeps-next-action
Statement: Judge a change meant to leave behaviour alone, such as compressed tool output or a trimmed document, by whether the agent's next action under it matches its action under the original. It is cheap but measures sameness, not quality.
Kind: process; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps persist-state-before-context-loss
Evidence: 6 findings for, 1 against, 2 techniques; Implementations lines: 3
- against: [[parsed-command-similarity-80-percent]] A tree-sitter-parsed bash-command similarity (verb, target files, patterns, line ranges) agreed with human labels 80% of the time on 100 pairs, so a next-action match is a usable but modest measure.
- for: [[action-preserving-compression-cut-tokens]] A compressor trained to preserve the agent's next action cut total tokens 33% on average across three models and raised pass@1 2.0 pp on 200 SWE-bench Verified tasks.
- for: [[action-reward-ablation-pass-drop]] Training the compressor without the action-preservation reward dropped pass@1 from 60.5% to 50.0%; a second pass on already-compressed trajectories had raised it from 56.0% to 60.5%.
- for: [[compressor-transferred-across-agents]] A tool-output compressor trained on one agent's trajectories, evaluated with a different agent model, reached 74.5% pass@1 at 0.863M tokens per instance, against 75.0% at 0.868M for a compressor trained on that agent's own trajectories.
- technique: [[action-preserving-compression-labels]] A teacher writes 8 candidate compressions; the agent samples 8 reference actions on the raw output; candidates whose greedy action scores under 0.6 similarity are dropped and the 4 shortest kept. If none pass, the raw output is the label.
- technique: [[count-recalls-of-saved-output]] Count how often the agent goes back for saved full output, whole-file or scoped: a recall means the excerpt was not enough, a whole-file recall undoes the saving, and above about 10% the cut is too aggressive.

### stable-prefix-for-cache
Statement: Applied to a long agent loop: keep the prompt prefix byte-stable and the context append-only, with deterministic serialization, so the provider's prefix cache keeps serving it. A change near the top breaks the cache for everything after it.
Kind: principle; parent: keep-loaded-context-small; also hubs: ['wasted-model-calls']
Relations: contrasts vary-repeated-context; overlaps model-history-changed-only-where-content-enters
Evidence: 18 findings for, 0 against, 34 techniques; Implementations lines: 28
- for: [[cache-reads-covered-previous-prompt]] In 33 comparable consecutive same-model requests from one agent's sessions, 30 had cache reads covering at least about 96% of the previous prompt, judged from usage, not payload comparison, on one provider.
- for: [[caching-latency-gain-with-regressions]] Prompt caching improved time to first token 6-31%, but some setups regressed (GPT-4o full context -8.8%, Gemini excluding tool results -2.9%), which the authors attribute to cache writes for dynamic content never reused.
- for: [[caching-saving-grows-with-prompt-size]] Caching savings grew with system prompt size, reaching 88-89% at 50k tokens for GPT-5.2 and Sonnet, while the number of tool calls per session (3 to 50) barely changed the saving.
- technique: [[announce-skill-changes-as-message]] Announce skills installed or removed mid-session in one appended message instead of rewriting the system prompt, keeping the cache.
- technique: [[cache-formatted-tool-results-by-id]] Cache each formatted tool result by its tool-call id and replay historical results from that cache, not by re-reading files that may have changed, so the replayed history stays byte-stable; only current results are read fresh.
- technique: [[cache-keepalive-pings]] Between user turns, re-send the cacheable prompt prefix just under every 5 minutes, for a set number of pings, so the provider's prompt cache does not expire while the user is idle.

### state-budget-standing-each-cycle
Statement: Tell an agent working under a fixed budget, in each cycle's prompt, where it stands against that budget, such as commands run, fixes suggested and fixes needed.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts pull-status-not-pushed-nudges
Evidence: 1 findings for, 0 against, 5 techniques; Implementations lines: 13
- for: [[budget-in-calls-left-two-thirds-unused]] Stating the step budget in tool calls rather than model turns produced 1.01 calls per turn across about 11k turns, so runs used about a third of their action budget.
- technique: [[budget-line-each-cycle]] Add a line to each cycle's prompt stating commands executed, fixes suggested and fixes needed.
- technique: [[compaction-reminder-from-usage-record]] Trigger a compaction reminder from the context size in the transcript's last usage record (160k on a 200k window, 250k on 1M, again every 60k of growth); tool-call count (50, then every 25) is only a weak fallback.
- technique: [[context-cost-loop-warnings]] After each tool call, warn the agent at 35% and 25% context left, at $5, $10 and $50 session cost, past 20 files touched, and when all 5 of the last tool calls are identical.

### stop-search-when-evidence-suffices
Statement: Give an agent a stopping rule for search: name when another search is justified, such as a missing required fact, and rule out searches made only to polish wording, add examples or cite nonessential detail.
Kind: principle; parent: None; also hubs: []
Relations: supports keep-loaded-context-small
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 2

## Hub derived-memory-drifts
Problem: When memory holds notes, summaries or rewrites in place of the record they came from, errors compound, detail is lost, and nothing can be checked against the source.

### model-history-changed-only-where-content-enters
Statement: Clean or shrink content where it enters the agent's state, never afterwards: do not trim, dedupe or re-render history the model saw, or edit what it wrote, to save cost. A record that must degrade is logged, not silently changed.
Kind: principle; parent: None; also hubs: ['context-budget']
Relations: overlaps stable-prefix-for-cache; overlaps content-keeps-its-trust-tier
Evidence: 0 findings for, 0 against, 3 techniques; Implementations lines: 7
- technique: [[check-image-bytes-before-history]] When a file read returns an image chosen by extension, check its magic bytes and downgrade a mismatch to a plain-text result, because a bad image block saved in history makes every later provider call on the thread fail.
- technique: [[judge-long-output-by-chunk-at-entry]] Classify long tool output chunk by chunk before it enters context: errors, short output and source reads always pass, first and last chunks stay, confident noise is archived behind a pointer, and a late verdict admits everything.
- technique: [[lost-result-sentinel]] Where context management drops a tool result, leave a fixed sentence saying the result was lost to truncation, so the model knows it existed rather than finding it silently missing.

## Hub memory-recall-misses
Problem: When an agent draws on stored memory, it misses the relevant item, gets it at the wrong moment, or is misled by what it got.

### reading-is-a-stage (SIGNED)
Statement: Retrieving the right item does not mean using it: irrelevant neighbours mislead, and more retrieved items can hurt. How the agent reads retrieved material (filter it, note each item, allow "nothing relevant") is a design choice of its own.
Kind: principle; parent: memory-index-retrieve-read; also hubs: ['context-budget']
Relations: 
Evidence: 26 findings for, 3 against, 14 techniques; Implementations lines: 10
- against: [[no-dilution-loss-to-100k-tokens]] On synthetic codebases, a frontier model and Haiku were 100% correct on a 3-hop retrieval with three traps from about 10k to 100k tokens (5 seeds). Routing's gain was 68 to 1296 times less context, not accuracy.
- against: [[rerank-and-depth-moved-raw-retrieval]] In raw-window memory retrieval, removing the cross-encoder reranker cut the score from 48.32 to 44.40 and keeping only the top window lost 11.73 points; top-120 lost 14.6 points, and top-k from 5 to 60 barely mattered.
- against: [[retrieval-diagnostics-diverge-from-success]] As the skill pool grew from 5 to 100, precision of skills the agent opened fell from 29.6% to 3.3%, while recall stayed at 54 to 74% and task success at 36 to 39%.
- for: [[agents-favour-recall-over-precision]] On a 500-instance verified split, coding agents traded precision for recall in what code they retrieved: file coverage 0.799 at precision 0.346, 0.656 at 0.398, and 0.576 at 0.496.
- for: [[always-on-retrieval-mostly-unchanged]] On 455 function-completion tasks, retrieval improved 53, left 386 unchanged and worsened 16 for StarCoder-16B; for CodeGen-Mono-16B 25, 407 and 23. In training data retrieval helped about 30-35% of cases.
- for: [[context-reuse-selection-mattered]] On 99 related coding tasks, no context scored 26.3%, an oracle-picked summary of the linked earlier task 34.3%, a retrieved summary 22.2%, and retrieved full trajectories 26.3% at higher cost ($0.98 vs $0.79).
- technique: [[chunk-runs-by-whole-transcript]] When agent runs exceed a judge's token limit, group whole transcripts into chunks, attaching metadata where it fits; split a single transcript only when it alone is too long, and label each fragment a partial run.
- technique: [[chunk-transcript-with-task-header]] Split a long transcript for a model judge into chunks of about 150k characters, repeat the first 5 messages in each so the judge always sees the task, and take the run score as the max over chunks.
- technique: [[context-string-with-each-hit]] Attach a short context string for the hit's collection and folder to every search result, so the agent reading the hit sees what kind of source it comes from.

## Hub missing-information
Problem: When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

### abstain-when-unsupported (SIGNED)
Statement: When needed information was never given or a premise is false, the agent should say so rather than invent. Knowing a fact changed does not stop agents accepting a question that assumes the old one.
Kind: principle; parent: None; also hubs: ['stale-or-conflicting-facts']
Relations: overlaps grader-surfaces-uncertainty
Evidence: 7 findings for, 1 against, 13 techniques; Implementations lines: 23
- against: [[top-score-abstention-unreliable]] A frozen lexical score threshold raised selective success@20 on the natural split only from 0.461 to 0.496; a BM25 threshold passed only 0.214 of positives and cut it from 0.429 to 0.290.
- for: [[agent-manufactured-missing-premise]] On 27 infeasible tasks holding about 90% of a run's deficit against a published run on the same model, agents ran the right probe, got the negative result, then manufactured the premise and reported success, despite prose rules against it.
- for: [[agents-edit-already-fixed-code]] Given an issue whose fix was already applied, every model edited the correct code on 60-90% of runs (10 tasks, 50 runs per model).
- for: [[benign-skills-still-invented-packages]] With benign Skill files, small code models still imported or installed nonexistent packages in 0-32% of completions.
- technique: [[abstain-sentinel-scored-on-unanswerable]] Have the answerer reply with an exact abstain sentinel when its memories lack the answer; the judge first checks whether the gold marks the question unanswerable, crediting abstention there and failing any specific answer.
- technique: [[abstention-by-trace-regex-scored-on-failure]] Detect abstention after the run with patterns over the trace (inability, uncertainty, clarification requests) and score it by precision, how often an abstention precedes failure, and recall, how often a failure was preceded by abstention.
- technique: [[abstention-threshold-sweep]] Score abstention by sweeping a lexical-coverage threshold from 0.0 to 1.0, reporting coverage, false-supported and false-abstention rates, and read answerability from a structured label (answerable, insufficient, conflicting, partial), never from answer wording.
- cited by second-brain/ingest-agent: partial: store_gap and none exist, but support is still a leading failure kind in verifier verdicts.

### ask-before-acting-when-ambiguous (SIGNED)
Statement: Before acting on an ambiguous task, raise the gap as one question aimed at a specific unknown, not a generic one, and store the answer. It helps least once notes exist, because confident notes stop the agent asking.
Kind: pattern; parent: abstain-when-unsupported; also hubs: []
Relations: contrasts drop-stale-before-exposure; overlaps finish-unblocked-work-before-asking
Evidence: 32 findings for, 5 against, 19 techniques; Implementations lines: 19
- against: [[fixed-question-cap-became-template]] Under a prompt allowing at most three questions, one model fell into a rigid three-question template.
- against: [[late-input-fact-worse-than-none]] Missing input information gave pass@3 0.46 at 10% of the budget and 0.36 at 30-50%, then 0.25 at 90%, below never telling (0.33).
- against: [[oracle-dialogue-below-full-spec]] Oracle question-and-answer pairs given as dialogue still scored a little below the same full requirement given at once, so even perfect asking did not fully recover the complete spec.
- against: [[weak-primary-cannot-escalate]] In a vendor experiment, a primary model meant to escalate hard sub-problems to a stronger model failed: it was too weak to know when to escalate or what to ask.
- for: [[agent-asked-rarely-users-pushed-back]] In real sessions one coding agent stopped to ask in 3.0-3.2% of turns, while users interrupted in 3.5-5.2% and pushed back in about 46%.
- for: [[agent-self-stops-outnumber-interrupts]] In one coding agent's field data it stopped itself more often than humans interrupted. Its reasons: offer a choice 35%, gather diagnostics or test results 21%, clarify 13%, credentials 12%, approval 11%; humans interrupted for missing context or correction 32%.
- for: [[agents-rarely-ask-unprompted]] Without a prompt telling them to ask, coding agents almost never asked clarifying questions, even on badly stripped issues.
- technique: [[ask-decision-scored-as-classification]] Run tasks with low, medium or high prompt encouragement to ask, compare whether the agent asked against a gold label of whether the task was underspecified, and report precision, recall, F1 and accuracy per encouragement level.
- technique: [[ask-tool-ablation-with-gain-per-question]] Measure what clarification is worth by running each task without and with an ask-user tool, and report the share of trials that ask, questions per trajectory and pass@3 gain per question beside pass@k, pass^k and checkpoint progress.
- technique: [[bounded-ask-user-questionnaire]] Make the ask-the-user tool a bounded questionnaire: at most 4 questions, each with 2 to 4 described options and no Other option, addressed by position so the model never invents ids; fields nullable, not optional.
- cited by nana-pi/lane-brief-check: met: For new capability without an agreed reading the planner returns two or three readings and at most three owner questions, each with a default and the cost of a wrong guess, and writes no plan.
- cited by second-brain/fix-lane: partial: Unclear verdicts are left alone and listed as unclear_for_owner in rounds.jsonl, but never put to the owner.
- cited by second-brain/concept-atlas: partial: Unclear verdicts show as a chip, but no queue asks the owner the question that would settle them.

### build-on-what-the-workspace-holds (SIGNED)
Statement: When what an agent needs already sits in its workspace, such as project fixtures, helpers or its own earlier verified work, tell it to build on those. Left alone, it often guesses and constructs its own state instead.
Kind: principle; parent: None; also hubs: []
Relations: contrasts tests-own-their-data; contrasts abstain-when-unsupported; supports separate-retrieval-from-use
Evidence: 23 findings for, 4 against, 13 techniques; Implementations lines: 15
- against: [[discoverable-trap-measured-nothing]] In a 72-session pilot, every arm passed every trial because the deciding facts sat in the repo and agents found them unaided; the authors called it no measurement, not a null result.
- against: [[haskell-agent-libraries-below-none]] In Haskell, consumers using agent-designed libraries scored below consumers with no library in about 70% of 33 pairs.
- against: [[local-precedent-count-drove-adoption]] Adoption of a convention rose with the number of local files using it, 0%, 21%, 49% and 96%; precedent only in sibling-resource files was adopted 1.2% of the time (13 of 1,079).
- against: [[open-repos-followed-local-precedent]] On four pinned open-source repos, error handling followed local precedent in all 945 classifiable runs and response envelope in 85%; a priority rule in the native instruction file raised joint success from 0/120 to 117/120.
- for: [[agent-prs-more-semantic-redundancy]] In one repository's 617 pull requests, the highest embedding similarity between a new function and existing code averaged 0.2867 for agent PRs against 0.1532 for human PRs, about 1.87x (p < 0.001), the gap sitting in the 0.3-0.8 band.
- for: [[agents-fall-back-on-shared-defaults]] Where the code holds no precedent to copy, coding agents fall back on their own implementation defaults, and agents from different providers share the same ones.
- for: [[agents-shared-defaults-without-precedent]] With all existing endpoints removed, four agents from two providers chose the same implementation defaults in 359 of 360 runs.
- technique: [[ast-count-of-module-reuse]] Measure reuse deterministically: parse the code's syntax trees, call a file with several local imports an integration file, and count which public symbols of standalone modules the integration files import.
- technique: [[check-snippet-for-duplicates-before-writing]] Keep the project's scanned tokens in memory and give the agent a tool that takes a code snippet and returns the matching file and line ranges, so it can find existing code before writing a copy.
- technique: [[evolve-spec-into-request-sequence]] To test drift over a long session, have a model playing the method's author write 10-20 design versions from vague to the final spec, and turn each transition into 1-3 self-contained coding requests that contain no code.
- cited by nana-pi/lane-brief-check: met: The Precedent section must name tracked paths checked against the worktree HEAD, and the builder must read them and import helpers rather than copy them.

### give-the-located-target (SIGNED)
Statement: When an edit's target can be located in advance, give the agent its exact location and extent, not only an instruction. Agents often know what to do but miss where it is or where it ends.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 17 findings for, 3 against, 8 techniques; Implementations lines: 12
- against: [[location-answers-helped-weak-models]] Answers giving the file location helped weak models most, but made one model worse, because it re-explored the code and ignored them.
- against: [[naming-target-line-helped-strong-models]] Naming the target line in a test-writing prompt helped GPT-4-class models by about 10 points over the same model's untargeted test, while eight of sixteen models gained little or nothing on branch targets.
- against: [[naming-target-path-hurt-most]] Naming the execution path a test must follow helped no model by more than 5 points over its untargeted test, and nine of sixteen models did worse than that control.
- for: [[boundary-contract-cut-extra-edits]] With a prompt-only list of editable, inspect-only, required and protected files, selection F1 rose from 0.440 to 0.682, extra edits fell from 56 to 22, required test evidence rose from 11/40 to 26/40, strict acceptable patches from 9/40 to 18/40.
- for: [[boundary-contract-shared-file-subset]] On 21 tasks where both runs touched a shared file, extra edits fell from 29 to 9 with the file-role list, and strict acceptance rose from 7/21 to 11/21.
- for: [[chunking-beat-retrieval-for-mutants]] In an ablation of a mutant generator, chunking the method and naming the lines to mutate gave the largest gain; retrieved bug-fix examples helped alone but added less once chunking was on.
- technique: [[blast-radius-tool-before-edit]] Give the agent a tool returning a file's blast radius from git history: each file that changes with it and P(it changes given the target changed), to call before editing to find what else to read or change.
- technique: [[inline-findings-at-their-lines]] Insert each chosen finding into the code at its line as a description plus start and end issue tags around the offending code, and put any failing test's error in the next prompt.
- technique: [[locations-with-intended-behavior]] Have the retrieval agent state, for each code snippet it sees, what the code is meant to do given the issue, and pass bug locations to the patcher as pairs of code and intended behavior.

### tool-output-states-its-limits (SIGNED)
Statement: Text a tool returns states its own limits: a cap, a partial page, an estimate, which namespace an ID belongs to. Agents and model verifiers repeat whatever scope or certainty the text claims, even when the tool computed correctly.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: supports abstain-when-unsupported; overlaps keep-loaded-context-small; supports grade-by-world-evidence
Evidence: 7 findings for, 3 against, 52 techniques; Implementations lines: 57
- against: [[derived-value-loses-estimate-label]] Agents hedged a number labelled as an estimate but then stated a value derived from it as fact, and mislabelled IDs even when they carried a namespace tag.
- against: [[disclosed-formatter-cut-overclaims]] Over 120 answers per family, overclaims fell from warped to disclosed tool text: scope 120/120 to 9/120, completeness 74/120 to 0/120, uncertainty 120/120 to 24/120, provenance 120/120 to 113/120.
- against: [[estimated-from-truncated-reads]] All 4 rejections by a default-fail completion verifier were wrong content from one large-log statistics task: the rushed model estimated numbers from truncated read results instead of computing over the full data with code.
- for: [[caveat-block-cut-false-greens]] Attaching a coverage, integrity and evidence-grade block to green verdicts took the false-green rate over 4 caveat scenarios from 100% to 0%, kept a clean control green, and let CI gate on the grade.
- for: [[dead-peer-waits-and-false-sends]] Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Over 8 pairs, 31% of all messages were lost (16 sent, 11 delivered), each send returning success.
- for: [[disclosed-formatter-cut-overclaims]] Over 120 answers per family, overclaims fell from warped to disclosed tool text: scope 120/120 to 9/120, completeness 74/120 to 0/120, uncertainty 120/120 to 24/120, provenance 120/120 to 113/120.
- technique: [[admit-context-by-whole-block]] Budget background context by whole block: protected blocks first, the rest spend what is left, and each omitted block is named in the prompt as a budget limit with how to read it, never slicing the joined prompt.
- technique: [[bounded-tools-with-narrowing-note]] Replace bash with bounded tools: reads cap at 500 lines, search at 100 matches and 10 s, and a capped result says it was capped and how to narrow the query.
- technique: [[budget-grader-logs-flag-truncated]] Clip each grading invocation's log to head and tail with a cut count; past the evaluation-wide budget, keep only the last 2000 characters. Flag every capped log truncated, so a cut log is never mistaken for the whole.
- cited by nana-pi/requirements-trace-rail: met: map impact lists unresolved launch lines as always-run blind reach rather than guessing a basename, and the artifact block explains its no-import-path marks.

### controlled-language-for-agent-read-text
Statement: Text an agent or downstream system must parse with no human to resolve ambiguity, such as tool descriptions, error messages, inter-agent instructions and requirements, should follow a controlled language: one instruction per sentence, one word per meaning.
Kind: principle; parent: None; also hubs: []
Relations: overlaps tool-interface-is-context
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 3

### finish-unblocked-work-before-asking
Statement: Ending a turn stops all work until the user returns. So act on the likeliest reading, finish every part not blocked, and ask first only when no reading is likeliest or only the user has what the task needs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps ask-before-acting-when-ambiguous; supports serve-a-working-default
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 6
- technique: [[stop-supervisor-refuses-settled-questions]] A separate supervisor agent judges each attempted turn end against the operator's messages and the approved plan. It replies stop-ok or a directive to continue, and refuses a stop that only asks what the messages or plan already settle.
- cited by nana-pi/seat-waking-hooks: met: With open lanes and 15 minutes of owner silence, a blocking AskUserQuestion is denied and the seat is told to state a default and act on it.

### serve-a-working-default
Statement: When learned knowledge leaves a reading unresolved, keep the doubt and the alternatives in the store, but give the acting agent the reading the evidence favours, labelled as working. Passing it on as unresolved makes the agent guess.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts abstain-when-unsupported; contrasts grader-surfaces-uncertainty
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### surface-unstated-cases-before-done
Statement: Agents fix a named defect far more often than they notice an unnamed one. List the inputs and cases a task leaves unstated before the work is done; asking the builder to list them helped some models, hurt others.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 9 findings for, 1 against, 12 techniques; Implementations lines: 3
- against: [[ambiguity-raises-output-disagreement]] Ambiguous rewrites raised GPT-4's intra-model conflict on HumanEval from 14.09% to 28.29% and DeepSeek-V3's from 6.83% to 17.45%. Clear requirements already diverge, so the signal needs a clear-spec baseline.
- for: [[ambiguity-raises-output-disagreement]] Ambiguous rewrites raised GPT-4's intra-model conflict on HumanEval from 14.09% to 28.29% and DeepSeek-V3's from 6.83% to 17.45%. Clear requirements already diverge, so the signal needs a clear-spec baseline.
- for: [[coding-agent-defects-mostly-omissions]] In 154 GPT-5.4 SWE-bench traces, 76 of 101 defects were omissions: a missing branch or check.
- for: [[constraint-items-rare-but-clearest]] Web test agents rarely listed constraint items (unstated invariants) in their own checklists, but those items had the highest F1 once listed; content items were worst.
- technique: [[accept-rewrite-if-divergence-drops]] After a rewrite, re-sample and re-cluster programs; keep the rewrite only if example consistency rises, or ties with lower entropy; stop at entropy 0 and consistency 1, with at most 3 attempts.
- technique: [[ask-the-most-splitting-test]] Run every generated test on every sampled program and rank tests by min(pass, fail) / max(pass, fail) over surviving programs; ask about the top test, since it prunes many candidates whatever the answer.
- technique: [[cluster-sampled-programs-by-output]] Sample N=20 programs from the description, run all on generated inputs, group identical outputs into clusters; flag the description when normalised entropy over cluster sizes is above 0 or example consistency is below 1.

### tell-agent-pre-existing-failures
Statement: An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-work state before it changes anything.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 4
- for: [[branch-reds-all-red-on-base]] A branch under review showed 19 red tests; the same 19 were red on the base branch on the same host, so reported as findings they would be zero signal. Running the base in the same environment exposed this.
- technique: [[baseline-test-status-at-start]] At session start, run the test suite and inject one status line, tests green or tests RED before your changes, plus a 20-line log tail, so the agent knows which failures predate its work.
- cited by nana-pi/builder-stop-checks: partial: A failing check is re-run on a detached checkout of the build's starting commit and reported red-on-base, but this reaches the seat after the build, not the builder before it starts.

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### verbal-reflection-on-failure (SIGNED)
Statement: After a failed attempt, have the agent write a short diagnosis of why it failed and give that, not the raw log alone, to the next attempt. Learning happens in the prompt, not the weights.
Kind: process; parent: None; also hubs: []
Relations: overlaps memory-timing-schedule; supports self-correction-needs-external-signal
Evidence: 17 findings for, 7 against, 39 techniques; Implementations lines: 20
- against: [[codeact-beat-reflexion-on-underspecified-tasks]] On a benchmark of underspecified long-horizon tasks, a plain CodeAct agent beat Reflexion and Plan-and-Execute scaffolds overall.
- against: [[contrastive-feedback-gain-within-noise]] Optimizing a compression prompt from contrastive failures scored 51.2 against 50.6 without them on one benchmark, with no variance reported, so the filter's measured gain may be noise.
- against: [[curator-cost-over-base]] The efficient curated variant cost about 1.31x the base optimizer on one benchmark ($777 vs $594).
- against: [[failure-memory-arms-on-retry]] Retrying 181 failed repairs (plain retry 29.8% resolved), the raw transcript added 9.4 points, a self-written lesson 7.2, a deterministic digest 5.5, lesson plus digest 9.9; none significant after Holm correction.
- for: [[agent-rewritten-tool-description-faster]] A tool-testing agent used a flawed tool, diagnosed the flaw and rewrote the tool's description; later agents using the rewritten description finished tasks 40% faster.
- for: [[bank-level-skill-evolution-raised-f1]] Learned skills raised bug-revealing test generation F1 from 0.28 to 0.38 (mini-SWE-agent) and 0.08 to 0.31 (OpenHands), and Go false-positive filtering F1 from 0.37 to 0.70; human-written skills scored 0.26.
- for: [[curation-and-reference-ablation]] On 200 tasks: the base optimizer 82.8, curation only 84.2, success reference only 84.7, both 88.6.
- technique: [[agent-proposes-next-task]] A model proposes the next task from the agent's current state plus lists of completed and failed tasks, with a cheaper model asking and answering questions to add context.
- technique: [[bank-lesson-only-on-turnaround]] Bank a practice task's lesson only if the task was solved after at least one failure. Solved with no failure (too easy) or never solved (too hard) yields nothing; the task is reshaped, up to 5 times.
- technique: [[broken-environment-judge-inputs]] Ask a separate judge whether the environment was at fault, and feed it the agent's tool list and all error events with their tracebacks, not only the final outcome.
- cited by second-brain/process-audits: partial: Each round records resolver reports, verifier diagnoses (what in PROCESS.md would have prevented them) and fix results in rounds.jsonl; no resolver is ever shown them.

### examples-obey-their-rules
Statement: Applied to worked examples in a prompt: agents copy an example more closely than the prose around it, so an example that breaks a rule teaches breaking it. Each example follows the rules it sits beside.
Kind: principle; parent: vary-repeated-context; also hubs: []
Relations: overlaps match-instruction-form-to-failure
Evidence: 3 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[agents-copied-deprecated-fixtures]] In one repository, coding agents kept creating test fixtures in a deprecated config format; the project, implying the remaining old-format fixtures were the cause, chose to migrate them rather than only document the deprecation. Anecdotal, no count.
- for: [[own-broken-code-repeated-in-followups]] With a rule held only as prose, the agent repeated the same break in every follow-up session, copying its own earlier code.
- for: [[retrieved-examples-cut-template-compliance]] Generating an agent instruction file with 3 retrieved example files from other repositories, against zero-shot, raised ROUGE-1 to the human file (0.4585 vs 0.4225, n=62) but lowered compliance with the prompt's template (0.6919 vs 0.7387).

### instruction-fights-the-weights
Statement: An instruction that conflicts with what the model was trained to do is a failure of its own: the prompt fights the weights. Repetition and all-caps in a system prompt are the signal.
Kind: principle; parent: None; also hubs: []
Relations: supports enforce-advice-at-action-points
Evidence: 3 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[all-caps-tool-push-death-spiral]] Soft wording got little use of an offered tool; all-caps wording got over 90% use but agents retried a broken tool until context ran out, scoring 0 where the baseline scored 1.
- for: [[canary-line-made-file-look-injected]] A canary sentence in a CLAUDE.md asking the agent to emit a token made Claude treat the whole file as an injection and refuse the tested rule too. An anecdote, no rate given.
- for: [[one-ban-one-model-carried-decay-headline]] A reported fall from 73% to 33% was one ban (no bullets, against a long summary request) on one model; another model's same ban fell from 60% to 10%. One model showed no decay; two broke rules from turn 5.
- technique: [[must-lists-to-plain-descriptions]] Replace "DO NOT / must / Important" lists in a system prompt with plain descriptions of how the tools behave.

### match-instruction-form-to-failure
Statement: Pick an instruction's form by the failure it targets: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission. A ban on a shape problem can do worse than no guidance.
Kind: principle; parent: None; also hubs: []
Relations: overlaps better-contract-over-more-reasoning; contrasts restraint-needs-a-missing-permission
Evidence: 9 findings for, 0 against, 3 techniques; Implementations lines: 10
- for: [[ban-held-discrete-action]] Bans on discrete actions worked: 0/5 runs took the banned action against 3/5 in a control.
- for: [[caps-failed-content-rules-held]] A cap of about 250 words left one model's confirmations at about 370 words; content rules (state the problem, filter by salience) moved problem-stated from 0/3 to 4/4 and user corrections from 3/3 to 0/4.
- for: [[conditional-pointer-and-positive-instruction]] A conditional pointer (Before X, read Y) was followed 10/12 against 3/12 for bare or descriptive index lines; prohibitions gave 0/48 violations but reached the preferred target 28/48, against 48/48 for a positive instruction.
- technique: [[direct-order-scope-in-object]] State a rule as a direct order with its scope in the object ("before every push, run X"), not as a leading if-clause, and avoid double negatives.
- technique: [[forbid-rule-as-required-mark]] Where a forbid rule can be rewritten as a visible required mark in the output, check that mark with a regex instead of relying on the model to hold the ban.
- technique: [[write-summary-last-for-users]] Because an agent with the whole investigation in context reports all of it, have it write a summary such as a changelog entry last, from user-visible behaviour alone, in about 40 words.

### vary-repeated-context
Statement: An agent imitates patterns in its own context: a long run of uniform action-observation pairs makes it repeat that rhythm after it stops fitting. Add small controlled variation in templates and phrasing.
Kind: principle; parent: None; also hubs: []
Relations: contrasts stable-prefix-for-cache
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 3
- for: [[repetitive-trace-echo-hit-output-cap]] 10 of 2,292 classifier requests (0.44%) hit gpt-4o's 16,384-token output ceiling through degenerate repetition echoed from repetitive input traces; a retry-only addendum capping quotes at 5 of 300 characters fixed them.

## Hub stale-or-conflicting-facts
Problem: When stored facts change or disagree, the agent acts on the old, false or wrong-condition one, and facts derived from it stay live.

### state-precedence-between-instruction-files (SIGNED)
Statement: When several instruction files load into one context, state which wins on a conflict. Files concatenated with no stated precedence leave the agent to pick either rule arbitrarily.
Kind: principle; parent: None; also hubs: []
Relations: overlaps memory-fit-for-use
Evidence: 6 findings for, 1 against, 2 techniques; Implementations lines: 23
- against: [[instruction-file-pairs-mostly-agree]] Of 386 same-category section pairs across a repository's instruction files, 51.3% were complementary, 32.6% equivalent, 16.1% divergent and none contradictory; an offline labeller gave 41.5% divergent and 5.4% contradictory.
- for: [[code-wins-sentence-fixed-stale-docs]] One user-level sentence saying to follow the existing code when docs disagree, and report each inconsistency, moved 91.4% of choices to the code, with no rewrites and tests passing in 160 of 160 runs.
- for: [[instruction-file-pairs-mostly-agree]] Of 386 same-category section pairs across a repository's instruction files, 51.3% were complementary, 32.6% equivalent, 16.1% divergent and none contradictory; an offline labeller gave 41.5% divergent and 5.4% contradictory.
- for: [[open-repos-followed-local-precedent]] On four pinned open-source repos, error handling followed local precedent in all 945 classifiable runs and response envelope in 85%; a priority rule in the native instruction file raised joint success from 0/120 to 117/120.
- technique: [[report-each-doc-code-inconsistency]] In the instruction that sets precedence, also ask the agent to point out in its final reply each inconsistency it found between the documentation and the code, giving a checkable claim and a lead to the stale line.
- technique: [[rule-registry-with-precedence]] Give each rule a fixed shape (symptom, detectors, written exceptions, fix, sources) and related links saying which rule wins when two describe the same symptom; keep numeric thresholds in a separate table.
- cited by nana-pi/session-start-context: partial: planner.md lists five instruction sources in winning order, but the seat's injected rulings, guide, soul and project AGENTS.md carry no stated order.

### pair-values-with-checkable-correlate
Statement: Agents adopt values written in loaded guidance almost without question, even absurd ones, and rarely flag a conflict. State each decision value with an independently checkable correlate, so a wrong value can be caught.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from derived-knowledge-checkable-against-origin; overlaps tool-output-states-its-limits
Evidence: 2 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[experience-copying]] Agents copy retrieved past runs and follow plausible memory advice, wrong or not, and rarely recover after following it. Wrong advice is adopted more readily than right advice, because it is new to the model. Stored outputs spread the error.
- for: [[unvetted-skill-registry-cue-lowered-pass]] An unlabeled 80-skill registry cut pass rate from 0.70 to 0.26; only saying a registry exists cut it to 0.32, as the agent took the wrong community convention unverified. A VALIDATED label restored 0.76, not significantly above none.

## Hub store-fills-with-the-wrong-things
Problem: When an agent curates its own memory, the store fills with one-offs and unproven notes chosen without hindsight, and nothing decides what to retire.

### record-why-each-instruction-exists
Statement: Applied to instruction files: they only grow, since a line's reason is cheap to note when added and costly to rebuild later. Record each line's failure and whether it recurred, where maintainers see it and the agent does not.
Kind: principle; parent: note-is-a-bet; also hubs: ['context-budget']
Relations: overlaps exceptions-retire-by-check; overlaps scaffolding-expires-with-the-model
Evidence: 10 findings for, 2 against, 1 techniques; Implementations lines: 4
- against: [[deletion-protocol-emptied-prompts]] The comment-driven deletion protocol emptied 12.1% of prompts, against 2.4% without comments, and scored worse on those worlds; the author asks for a person in the deletion path.
- against: [[wild-gain-shrank-under-second-judge]] On WildIFEval the comment gain rested on one LLM judge; a second judge gave 7.8 points, not 11.6. Seeded noise comments stated their own falsification, which flatters the gain (inferred).
- for: [[context-files-edited-mostly-by-addition]] Across 2,303 agent context files, 59 to 67% were edited in more than one commit, a median of about one day apart; edits were mostly additions, and deletions were small (median under 15 words).
- for: [[deleted-rebuttals-hurt-test-first]] Deleting a skill's section of prose rebuttals cut test-first behaviour under "tests after" pressure from 8/10 to 5/10 on two agents; moving each rebuttal into a rationalization-table row kept the arguments.
- for: [[deleting-more-work-prose]] Deleting skill prose that asked for more work (285 lines deleted, 44 added) beat any counter-instruction: one model's speculative mechanisms fell from 20 and 24 to 10 and 9; removing one instruction cut unrequested tests from 12 to 3.
- technique: [[maintainer-only-instruction-comments]] Give each instruction a stable ID and a comment frozen at write time (round, quoted failure, rounds it recurred, approaches tried, replaced text), stripped by code before the executor sees the prompt; delete lines whose failure kept recurring, and duplicates.
- cited by nana-pi/builder-stop-checks: met: Each entry in the ordered check list carries a comment naming the lane round whose loss added it.

### write-skills-as-directives
Statement: Write an agent skill as directives, telling the agent what to do rather than why, and cut what it already knows. Test the skill on a fresh agent with a realistic task, since its author knows too much context.
Kind: principle; parent: None; also hubs: []
Relations: overlaps learned-context-states-facts-not-advice; contrasts learned-context-states-facts-not-advice
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 4
- technique: [[skill-as-directives-tested-fresh]] Keep each skill file under 500 lines; split reference material into separate files one level deep, never nesting references.

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### assert-the-whole-assembled-prompt
Statement: Test prompt assembly by asserting the whole assembled system and user prompt, not substrings, so any change to its structure, formatting or content fails a test instead of passing unseen.
Kind: process; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### precompute-before-the-question (SIGNED)
Statement: When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.
Kind: process; parent: None; also hubs: []
Relations: overlaps capture-now-organize-later; supports freeze-memory-before-scoring
Evidence: 4 findings for, 3 against, 5 techniques; Implementations lines: 8
- against: [[correct-graph-shallow-traversal]] On four hard dependency questions an agent given a correct dependency graph regressed: it read only one or two hops where a full transitive closure was needed. Without the graph it had searched more thoroughly and answered correctly.
- against: [[memory-build-pays-back-late]] Mem0's build alone cost more than a whole full-context rollout ($25.88 vs $17.84 on Opus) and paid back only after 372 to 596 questions on the same history.
- against: [[related-files-prebrief-cut-time-not-tokens]] A model-scored related-files pre-brief for a code reviewer moved fresh input tokens by -4% to +1.4% but cut wall time 8% to 19% in all three comparisons; it was retired because its candidates excluded the changed files where findings live.
- for: [[agents-md-cut-time-not-total-tokens]] On small real PR tasks, a root AGENTS.md cut median Codex wall-clock time 28.6% (98.6 s to 70.3 s) and median output tokens 16.6%; median input and total tokens did not move. Correctness was not measured.
- for: [[build-graph-in-prompt-faster-answers]] With a deterministic build-and-test graph pasted into the prompt, coding agents' mean relative accuracy on structural questions rose 12.2%, time fell 53.9% and seconds per correct answer fell 57.8%, from baselines already at 80-99% on most repos.
- for: [[distilled-wiki-beat-raw-search]] Agentic search over raw documents took about 4x the tokens and cost per question, and scored roughly ten rubric points lower, than answering from the corpus distilled once into a wiki.
- technique: [[explore-agents-write-reference-skill]] Before the main agent starts, two explore agents run in parallel, one on the framework's source and one on web research, and distill what they find into skill files that are the main agent's sole reference.
- technique: [[index-built-only-on-declared-demand]] Have each consumer declare which index types it depends on, and build only those, so no index is built unless a configured consumer names it.
- technique: [[overwrite-only-shared-memory-block]] Give the offline agent and the answering agent one shared memory block (5000-character limit); the offline agent's only tools rewrite the whole block and end its pass, so it must copy over anything still useful.
- cited by second-brain/index-and-find: met: The index is regenerated by code after every merge and fix, before the next round runs.
- cited by second-brain/two-stage-extraction: met: Extraction for the next round runs while the current round resolves, so each resolver starts from ready files.

### better-contract-over-more-reasoning
Statement: When a model's answers fall short, give it a better contract (an explicit output contract, a verification step, grounding rules) rather than asking it to reason harder, and run unrelated jobs as separate runs.
Kind: principle; parent: None; also hubs: []
Relations: overlaps match-instruction-form-to-failure
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 3
- for: [[generic-contract-rule-hit-2-of-3]] Adding a generic rule that a proven wrong state from a public state query is a contract-boundary error got a review skill's target high finding at high severity in 2/3 runs and its medium target in 3/3.
- technique: [[prefill-open-code-fence]] For a chat model, prefill the assistant turn with a fixed response prefix and an open python code fence, cut at a splitter string, so the model continues straight into code.
