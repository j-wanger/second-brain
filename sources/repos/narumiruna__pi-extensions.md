---
repo: narumiruna__pi-extensions
url: https://github.com/narumiruna/pi-extensions
commit: 0e205e39de058487016c03117594a05fbbbca842
studied: 2026-11-16
files_read: [README.md, AGENTS.md, packages/pi-codex-compact/benchmark/README.md, packages/pi-codex-compact/benchmark/case-studies/frontier-2026-10-18/README.md, packages/pi-codex-compact/benchmark/protocols/CALIBRATION-V3.md, packages/pi-context-management/docs/context-management.md, packages/pi-context-management/src/context-window.ts, packages/pi-context-management/src/recall-context.ts, packages/pi-subagents/docs/design-principles.md, packages/pi-subagents/src/process.ts, packages/pi-cache-hit-monitor/README.md, packages/pi-cache-hit-monitor/src/metrics.ts, packages/pi-goal/README.md, packages/pi-goal/docs/continuation-lifecycle.md, packages/pi-goal/src/safety.ts]
---
A monorepo of extensions for the Pi coding agent: compaction alternatives with a benchmark harness, summary-free context rollover with recall tools, isolated subagents, goal-continuation loops and prompt-cache diagnostics.

## Items

### 1. finding: In v3 calibration on 50K-token synthetic histories, at density 120 Codex Remote V2 compaction retained all answers while Pi-native plaintext compaction retained about half; the full-context control scored 675 of 675 and repeated probes disagreed 0 of 2,025 times.
file: `packages/pi-codex-compact/benchmark/protocols/CALIBRATION-V3.md`
> - Full-context control: 675 of 675 answers, passed.
> - Evaluator disagreement: 0 of 2,025 answer comparisons, passed.
> - Recorded estimated cost: $10.348713.
file: `packages/pi-codex-compact/benchmark/protocols/CALIBRATION-V3.md`
> Density 120 was selected as the shoulder because Codex retained all answers while Pi retained about half.
>
> Density 160 was selected as the stress point because both arms degraded and Codex reached the lowest observed calibration rate.
>
> Density 200 was not selected because its single Codex artifact returned to perfect recall, so it did not provide a stable observed stress point.
file: `packages/pi-codex-compact/benchmark/README.md`
> The calibration used seed 111 only and remains diagnostic evidence.
file: `packages/pi-codex-compact/benchmark/README.md`
> The default 50K fixture is a controlled manual-compaction study and does not represent automatic compaction near a model's context limit.
limits: seed 111 only, diagnostic not confirmatory; single Codex artifact at density 200; synthetic exact-state recall, not coding quality; controlled manual 50K compaction, not automatic-threshold; nominal 20K retention settings are not equal information capacities; model labelled gpt-5.6-sol; Remote V2 is an undocumented hosted protocol.

### 2. finding: On one real 33,815-token engineering conversation, the Remote V2 plugin fully answered 8 of 12 question bundles after compaction versus 6 of 12 for Pi native, but used more recall input tokens (5,779 vs 4,288).
file: `packages/pi-codex-compact/benchmark/case-studies/frontier-2026-10-18/README.md`
> | PASS | 6/12 (50.0%) | 8/12 (66.7%) |
> | PARTIAL | 5/12 | 3/12 |
> | MISSING | 1/12 | 1/12 |
file: `packages/pi-codex-compact/benchmark/case-studies/frontier-2026-10-18/README.md`
> | Conversation | 38 user/assistant/tool-result messages; 33,815 Pi-estimated tokens |
file: `packages/pi-codex-compact/benchmark/case-studies/frontier-2026-10-18/README.md`
> The plugin's 278-character summary is only a notice. Its real state includes retained user items and an opaque checkpoint. Pi's local after-estimate does not measure opaque tokenizer usage, so it cannot support a compression-ratio claim. In this case the plugin's measured recall input was larger, not smaller: 5,779 versus 4,288 tokens.
limits: one private case, one artifact per method and one combined 12-question response each; no full-context control, repeated probe, blinded reviewer or balanced order; questions not independent, no significance test; non-blinded manual grading; native compaction used reasoning xhigh while the plugin payload had none; model gpt-6.1-sol is a contributor label; cache state not controlled; native recall hit two 429s.

### 3. finding: Pi native compaction kept only the first 2000 characters of each tool result before summarizing, so five exact values were absent from its input; the plugin sent them but still failed to recall them.
file: `packages/pi-codex-compact/benchmark/case-studies/frontier-2026-10-18/README.md`
> Pi 1.3.0's native conversation serializer retained the first 2000 characters of each tool result before producing the summary request. The plugin submitted the full structured history in this case. Several exact test values and error rules were beyond the native truncation boundary. The plugin avoided that input loss, but full input did not guarantee exact recall: the five host values appeared in its request and were not recovered later. The responses alone cannot separate checkpoint loss from a recall failure.
limits: same single case as item 2; responses cannot separate checkpoint loss from recall failure.

### 4. idea: A compaction comparison must not treat equal nominal retention settings as equal information capacity, should include an uncompressed full-context control, and should lock its protocol and fresh seeds before any provider run.
file: `packages/pi-codex-compact/benchmark/README.md`
> The default `matched-tail` profile gives Pi and Codex nominal 20K retention settings.
>
> Those settings are not equal information capacities.
file: `packages/pi-codex-compact/benchmark/README.md`
> The uncompressed full-context control must also score at least 98% in every fixture.
file: `packages/pi-codex-compact/benchmark/README.md`
> Never configure one arm from the observed output of its paired treatment.

### 5. technique: Summary-free rollover: at compaction the model-visible prefix is hidden behind a marker naming the window lineage, the model recalls old history or notes via tools, and a fingerprint mismatch fails closed.
file: `packages/pi-context-management/src/context-window.ts`
>     "Call context_management_start_new_context when a fresh context is needed. Important information is not summarized automatically.",
file: `packages/pi-context-management/src/context-window.ts`
>     if (fingerprintMessage(message, fingerprintBudget) === details.keptMessageFingerprints[fingerprintIndex]) {
file: `packages/pi-context-management/docs/context-management.md`
> The extension preserves Pi's prepared `firstKeptEntryId`, so the session remains structurally valid.
> Its `context` hook removes only the exact retained-message prefix recorded in the latest supported
> experimental compaction details. A mismatch leaves Pi's context unchanged rather than risking data
> loss.

### 6. technique: Recall tool responses are hard-bounded: 512-character queries, 20 matches per search page, 32 KiB per response, with cursors for more and explicit failure at scan limits.
file: `packages/pi-context-management/src/recall-context.ts`
> export const MAX_RECALL_QUERY_LENGTH = 512;
> export const MAX_RECALL_RESULT_BYTES = 32 * 1024;
> export const MAX_RECALL_MATCHES = 20;
file: `packages/pi-context-management/docs/context-management.md`
> Long reads and additional list or search matches use cursors. History actions fail explicitly when
> an applicable entry-visit, read-scan, search-scan, or response limit is reached instead of continuing
> unbounded work.

### 7. technique: Subagents are spawned as fresh Pi processes with no session, extensions, skills or prompt templates, and only an explicit tool list and attachments; history-dependent work stays in the parent thread.
file: `packages/pi-subagents/src/process.ts`
>     "--mode",
>     "rpc",
>     "--no-session",
>     "--no-extensions",
>     "--no-skills",
>     "--no-prompt-templates",
file: `packages/pi-subagents/docs/design-principles.md`
> If work depends on substantial history from the current conversation, continue in the current thread instead of copying that history into a new subagent.

### 8. technique: A cache monitor compares consecutive requests in one prefix epoch and counts "re-billed" tokens: the shared prompt prefix not covered by cacheRead, resetting comparisons across compaction.
file: `packages/pi-cache-hit-monitor/src/metrics.ts`
>   if (previous.epoch !== current.epoch) return null;
>   const reusablePrefixTokens = Math.min(previous.promptTokens, current.promptTokens);
>   const reusedTokens = Math.min(current.cacheRead, reusablePrefixTokens);
>   const rebilledTokens = Math.max(0, reusablePrefixTokens - reusedTokens);

### 9. technique: An autonomous goal loop pauses after repeated identical tool-free outputs (hash fingerprint of visible assistant text, default 3 runs) and after an automatic-response cap (default 25).
file: `packages/pi-goal/src/safety.ts`
>   if (toolAttempted) return { toolFreeRepeatCount: 0 };
>   const fingerprint = fingerprintVisibleAssistantOutput(messages);
file: `packages/pi-goal/README.md`
>     "automaticTurns": 25,
>     "noProgressTurns": 3
file: `packages/pi-goal/README.md`
> The no-progress guard pauses repeated tool-free output.
