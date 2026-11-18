---
name: Merge the prior snapshot, then ask what the new one omitted
kind: technique
attached_to:
  - {to: compaction-carries-the-next-action, as: technique}
---
Compress history at 0.5 of the token limit, keeping the latest 0.3 verbatim; summarize the rest into a state snapshot that must merge any previous snapshot, then a second turn asks what the snapshot omitted and revises it.

## Sources
- sources/repos/google-gemini__gemini-cli.md: chatCompressionService.ts; the probe asks for omitted technical details, file paths, tool results or user constraints; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
- 2026-11-17 f-b129: moved from persist-state-before-context-loss to compaction-carries-the-next-action (verifier b129, log 17830), which already holds Gemini CLI's post-compaction probe; the forced merge of the previous snapshot recorded as the case to avoid on derive-from-raw-not-prior-summaries
