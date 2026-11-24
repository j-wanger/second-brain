---
repo: harbor-framework__harbor
lens: coverage
---
## Items

### finding: Harbor's SWT-bench adapter README says repair-built code agents often beat specialized test-generation systems; on 433 Verified tasks, three agents with claude-haiku-4-5 reached 20.32-22.63% resolved
file: `adapters/swtbench/README.md`
> Experiments show that **LLM-based code agents**—originally designed for code repair—perform surprisingly well at test generation, often outperforming specialized test generation systems.  
file: `adapters/swtbench/README.md`
> | claude-code | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 20.55                          | 20.55                  |
> | terminus-2  | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 22.63                          | 22.63                  |
> | openhands   | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 20.32                          | 20.32                  |
limits: The 'outperforming' claim repeats the SWT-Bench paper secondhand with no numbers here; the table is a parity check of the adapter, not a comparison with pipeline tools; repo-level bug reproduction, not unit tests.
decision: verification/9 (condition): For issue-driven, repo-level reproduction tests, a general agent loop is a strong alternative to a fixed generation pipeline, which limits where the pipeline Default applies.
