---
name: A truncated or empty model reply fails the run with its own exit code
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When the model stops for length, exit with a distinct code and print no partial answer; any other non-stop reason, an empty final message or a hit step cap also fails, with no retry.

## Sources
- notes/items/gh-balanov-uncut.md: internal/harness/run.go; length exits 3, step cap exits 4
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py counts a reply cut at the output cap as empty, which reads as no findings (the case to avoid)
- sources/repos/Balanov__uncut.md: run.go and README exit codes; finish_reason length or max_tokens exits 3, partial answer rejected
- sources/repos/BoundaryML__baml.md: runner.baml throws max-tokens truncation and refusals as typed errors with the turn on the record, never re-asked as schema failures
- sources/repos/besionisrael__assure-harness.md: study/assure/llm.py; refusal fallbacks to another model are off, since a silent switch would bias the comparison (unmeasured)
- sources/repos/gepa-ai__gepa.md: reflection output cut for length or max tokens, or with an unclosed think block, is a failed proposal (unmeasured)
- sources/repos/langchain-ai__deepagents.md: output_truncation.py turns an empty reply truncated by the provider into a typed error so the run fails visibly; sub-agent truncations become task-tool errors, partial answers carry a warning; unmeasured

## History
- 2026-11-16 b20: created from UNCUT
- 2026-11-16 f-b37: Sources line from the raw LLM code review benchmark, as the case to avoid (verifier b37, log 4990), replacing the technique truncated-reply-scored-empty
- 2026-11-17 b89: Sources line from the repo note
- 2026-11-17 b90: Sources line from the BAML repo
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
- 2026-11-18 b137: Sources line from the deepagents repo study
