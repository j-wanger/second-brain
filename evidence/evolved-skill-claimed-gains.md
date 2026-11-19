---
name: An evolved repo skill file was claimed to raise pass rates
aliases: [gskill claim]
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Evolving a repo's skill file by reflective search was claimed to raise pass rate from 55% to 82% on one repo and 24% to 93% on another, transferring to a second agent. Authors' blog claims, unverified.

## Sources
- notes/items/gh-gepa-ai-gepa.md: gskill blog post; about 200 train, 50 validation and 60 test tasks; not verified by the note
- sources/repos/gepa-ai__gepa.md: the gskill post: the learned skills under Claude Code raised Haiku 4.5 on Bleve from 79.3% to 98.3% (its summary says 100%); Sonnet 4.5 was saturated; about 60 test tasks per repository, trials not stated

## History
- 2026-11-16 b8: created from GEPA
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; a reflective-search gain with no archive comparison; it shows pass rate moving with a skill file while the agent is fixed); attached to record-harness-version as evidence+
