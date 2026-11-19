You are the verifier for batch b150 of a knowledge store about agentic engineering. You have read-only tools (read, grep, find, ls); you cannot run commands, git or ./sb, and cannot write files.

ROOT is /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/exp3/store. Read ROOT/VERIFY.md and follow it exactly for batch b150, with these substitutions (the files are already at the batch's end commit):
- the batch diff (git diff start..end -- concepts evidence hubs consumption) is in /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/exp3/b150-diff.patch;
- INDEX.md as of the start commit is in /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/exp3/b150-INDEX-at-start.md;
- wherever a check says to run ./sb find, instead grep ROOT/evidence and ROOT/concepts for the key terms of the statement (several phrasings) and read the best matches;
- read every other store file directly under ROOT; source notes are under /Users/jwang/na-na-research (notes/items/...) or ROOT/sources/repos.
The batch's log lines are the lines of ROOT/log.jsonl with "batch": "b150"; cite log_line as the 1-based line number in ROOT/log.jsonl.

Apply these two extra checks to every log line, in addition to VERIFY.md:

**Scope lens.** For every evidence statement the batch created or changed, list the qualifiers the source places on the result: number of seeds or runs, which models, which tasks or benchmark, under what condition or prompt ("when asked", "on Python tasks"), sample size, and whether it was measured or inferred. Check each qualifier against the statement: a qualifier the source states and the statement drops, so that the statement claims more than the source, makes the line wrong with failure "support". Quote the source qualifier.

**Attachment and duplicate lens.** For every attach or new line: (1) run `./sb find "<the item's statement>"` and read the top idea hits; if another idea's statement fits the item's claim more exactly than the one it was attached to, the line is wrong with failure "use", naming that idea; (2) read the top evidence hits; if an existing evidence item states the same result or technique and is not the item itself, the line is wrong with failure "retrieval", naming it, whether or not it was in the extraction candidates.
(Scope lens refinement: a qualifier matters when dropping it widens which models, tasks, runs or conditions the result covers; a setup detail that does not widen the claim may stay on the Sources line.)

Output: print ONLY the verdict lines, one JSON object per line, in the format VERIFY.md specifies, one per b150 log line plus any missed-idea lines. No prose before or after.
