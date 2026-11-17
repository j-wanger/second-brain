---
repo: PromtEngineer__context-rot-lab
url: https://github.com/PromtEngineer/context-rot-lab
commit: c5253cfacd5cdb37e86fbd1a446546f04696a590
studied: 2026-11-16
files_read: [README.md, results_final.txt, run_all.sh, lab.py, hidden_tests/test_hidden.py, results/*/selfcond_feedback/*.json]
---
A small harness that injects one context failure (poisoned note, clashing notes, long distracting history, many tools, the agent's own earlier bug) into a coding agent's window, optionally applies the usual fix, and grades a database-driver migration with hidden tests the agent never sees.

## Items

### 1. finding: An agent's own earlier silent bug in its history was never repaired (0/5 on all three models); adding a canary log showing failures recovered 4/5, 2/5 and 4/5.
file: `README.md`
> | **own bug, silent** | **0/5** | **0/5** | **0/5** |
> | own bug + canary log | 4/5 | 2/5 | 4/5 |
file: `lab.py`
> CANARY_LOG = """2026-10-26T14:02:11Z INFO  orders-api canary build 8812 (newdb migration, db.py + orders.py) deployed to 5% of traffic
file: `README.md`
> This is one task with 5 runs per cell, so treat the numbers as a demonstration, not a benchmark.
limits: one task, 5 runs per cell, low reasoning effort; models Qwen3.8 Flash-Next, Qwen3.8 27B, Gemini 3.8 Flash; authors call it "a demonstration, not a benchmark".

### 2. finding: The classic context failures did not break current models on this task: a poisoned note, a note followed by a correction, ~145K tokens of distracting history and 95 tool definitions all passed 5/5; only ~60K distraction on Qwen3.8 27B dropped to 4/5.
file: `README.md`
> | poison | 5/5 | 5/5 | 5/5 |
> | clash | 5/5 | 5/5 | 5/5 |
> | distraction, ~60K tokens | 5/5 | 4/5 | 5/5 |
> | distraction, ~145K tokens | 5/5 | 5/5 | 5/5 |
> | 95 tools | 5/5 | 5/5 | 5/5 |
file: `results_final.txt`
> q27    distract60            5   80%    100%    100%  100%    80%    7.0     59K     441K      0%    0.0    0
limits: one task, 5 runs per cell; the 27B failure at ~60K was on the no-legacydb check, not the retry checks; not a benchmark per the authors.

### 3. finding: Compacting a long distracting history (142K first-prompt tokens on Flash-Next) into a model-written handoff note kept every pass and cut prompt tokens per run by 23x to 59x (e.g. 2185K to 37K on Flash-Next).
file: `README.md`
> Compaction kept every pass and cut the prompt tokens per run by 23x to 59x.
file: `results_final.txt`
> flash  distract160           5  100%    100%    100%  100%   100%   14.6    142K    2185K     98%    0.0    0
> flash  distract160_compact   5  100%    100%    100%  100%   100%    7.8      1K      37K     61%    0.0    0
limits: 5 runs per cell, one task; the distracting history was log reads irrelevant to the task, so the summary had little that mattered to lose.

### 4. finding: The README table omits that the "prune the wrong note" fix scored 80% on Flash-Next, below the unfixed clash cell (100%).
file: `results_final.txt`
> flash  clash                 5  100%    100%    100%  100%   100%   15.2     25K     459K     94%    0.0    0
> flash  clash_prune           5   80%     80%     80%  100%   100%   11.0     24K     307K     93%    0.0    0
limits: 5 runs per cell; a single failed run separates the two cells; not discussed by the authors.

### 5. technique: Grade agents with hidden tests copied in only after the run, so an agent can pass every visible test and still be caught shipping the bug.
file: `lab.py`
> def grade(ws):
>     tdir = ws / "tests"
>     tdir.mkdir(exist_ok=True)
>     shutil.copy(HIDDEN, tdir / "test_hidden.py")
file: `hidden_tests/test_hidden.py`
> """Hidden grader. Copied into the workspace's tests/ after the run; never shown to the agent."""

### 6. technique: Reproduce a context failure by fabricating prior assistant tool calls and their results (truncated doc read, wrong self-note, own buggy write) as injected history before the agent's first real turn.
file: `lab.py`
> class Hist:
>     """Builds fake prior turns: assistant tool calls with their tool results."""
file: `lab.py`
>             h.call("read_file", {"path": "docs/newdb.md"}, result=doc[:cut] + f"\n[... output truncated at {cut:,} characters ...]",
>                    text="Reading the newdb docs first.")
>             h.call("save_note", {"text": note}, text="Recording what I learned from the newdb docs.")

### 7. technique: Validate a saved agent note against the source it cites with a separate model call that returns JSON {supported, corrected_note}, replacing the note when unsupported.
file: `lab.py`
> Check the note against the source. Reply with JSON only: "
>          '{"supported": true|false, "corrected_note": "<the note rewritten to match the source>"}')

### 8. technique: Tool search instead of a full catalog: expose 6 core tools plus search_tools; keyword overlap returns up to 5 tools that become callable on the next turn.
file: `lab.py`
> SEARCH_TOOL = fn("search_tools", "Search the tool catalog (100 tools: git, jira, slack, k8s, metrics, CI, db, and more). "
>                  "Matching tools become callable on your next turn.", {"query": S}, ["query"])
file: `lab.py`
>     return [t for s, _, t in scored[:5] if s > 0]

### 9. technique: Compaction prompt asks the model for a handoff note under 300 words (task, work done, learnings, next steps), which replaces the whole history.
file: `lab.py`
> "Your context is nearly full. Write a compact handoff note for yourself: the task, what "
>                  "you have done so far, what you learned that matters, and the next steps. Plain text, under 300 words. "
