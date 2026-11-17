---
repo: anthropics__claude-quickstarts
url: https://github.com/anthropics/claude-quickstarts
commit: 8ef47d719eba5379ff8f38133f5defcc499e856f
studied: 2026-11-16
files_read: [README.md, autonomous-coding/README.md, autonomous-coding/agent.py, autonomous-coding/security.py, autonomous-coding/client.py, autonomous-coding/prompts/coding_prompt.md, computer-use-best-practices/README.md, computer-use-best-practices/computer_use/formatters.py, computer-use-best-practices/computer_use/loop.py, computer-use-best-practices/constants.py, managed-agents/knowledge-wiki/README.md, managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb, managed-agents/daily-brief/README.md, managed-agents/daily-brief/agents/daily-brief/agent.md, managed-agents/daily-brief/agents/daily-brief/deployment.md, managed-agents/self-hosted-sandboxes/openshell-policy/ARCHITECTURE.md]
---
A collection of Anthropic reference projects for building on Claude: computer- and browser-use agent loops, a long-running autonomous coding harness, and many Managed Agents examples (scheduled agents, memory-store knowledge wikis, self-hosted sandboxes). The richest agent material is in computer-use-best-practices, autonomous-coding and the managed-agents examples.

## Items

### 1. technique: Cache-friendly screenshot pruning: instead of keeping the last N images (which changes the prefix every turn), the kept count steps from 3 up to 3+40-1 and then drops back, so the prefix changes once every 40 turns.
file: `computer-use-best-practices/computer_use/formatters.py`
> class StripImagesAtIntervals:
>     """Cache-friendly image bounding.
> 
>     Keeps ``(total % interval) + min_images`` images. As new
>     screenshots arrive the kept-count steps 3, 4, …, 3+interval-1, 3, 4, … so
>     the set of *removed* images (and therefore the serialized request prefix)
>     only changes once every `interval` turns.
>     """
file: `computer-use-best-practices/constants.py`
>     image_prune_min: int = 3
>     image_prune_interval: int = 40
file: `computer-use-best-practices/README.md`
> A computer-use trajectory accumulates a screenshot on almost every turn, and
> each screenshot is roughly 1,500 input tokens. After 30 turns the image
> history alone is ~45k tokens that you re-send (and pay for) on every API
> call.

### 2. technique: Prompt-cache breakpoints go on the system prompt plus the last 3 cacheable body blocks (tool results or compaction blocks), cleared and re-set each turn, so a ladder of earlier breakpoints can still hit when the prefix shifts.
file: `computer-use-best-practices/computer_use/loop.py`
> # The API allows 4 cache breakpoints; one is on the system prompt, so spend up
> # to 3 in the body. A small ladder means that on the rare turn where the prefix
> # shifts (e.g. the image-prune interval rolls over) an earlier breakpoint can
> # still hit.
> _MAX_BODY_CACHE_BREAKPOINTS = 3

### 3. idea: Pruning and server-side summarization both bound context but trade differently: summarization costs an extra full call and a cold cache yet keeps a textual account; pruning is cheap per event but never removes text turns, so it can cost more over many turns.
file: `computer-use-best-practices/README.md`
> - **Summarization is the more expensive event.** It is a full extra API turn
>   (the entire conversation goes in, a multi-paragraph summary comes out) and
>   the next turn starts with a cold cache because the prefix is brand new. By
>   comparison, an interval-prune rollover only re-processes the suffix that
>   changed and produces no output tokens. Pruning will be much faster and cheaper
>   in the short run but may end up being more expensive in the long run (across many
>   future turns) image pruning will never delete user/assistant messages and these
>   can accumulate over time.
> - **Summarization preserves more information.** A summary keeps a textual
>   account of what happened; pruning just deletes old screenshots outright.
file: `computer-use-best-practices/constants.py`
>     autocompaction_trigger_tokens: int = 150_000

### 4. technique: After a lone single-action click/type/scroll call, the harness appends a reminder to the tool result nudging the model toward batch tools, to cut turns and cost.
file: `computer-use-best-practices/computer_use/loop.py`
> def _should_nudge_batch(tool_uses: list[Any]) -> bool:
>     """Only nudge after a lone click/type/key/scroll/wait, not after
>     screenshots or batch calls (which is what the model is told to do anyway).
file: `computer-use-best-practices/constants.py`
> BATCH_REMINDER = (
>     "<reminder>You ran a single standalone tool call, you should use the computer_batch"
>     " and browser_batch tools extensively for efficiency.</reminder>"
> )

### 5. technique: Long-running coding uses two agents across fresh-context sessions: an initializer writes a 200-item feature list, then each coding session picks the next failing feature, may only flip its "passes" field after verification, and commits to git.
file: `autonomous-coding/agent.py`
>         # Choose prompt based on session type
>         if is_first_run:
>             prompt = get_initializer_prompt()
>             is_first_run = False  # Only use initializer once
>         else:
>             prompt = get_coding_prompt()
file: `autonomous-coding/prompts/coding_prompt.md`
> **YOU CAN ONLY MODIFY ONE FIELD: "passes"**
file: `autonomous-coding/prompts/coding_prompt.md`
> **NEVER:**
> - Remove tests
> - Edit test descriptions
> - Modify test steps
> - Combine or consolidate tests
> - Reorder tests
file: `autonomous-coding/README.md`
> 1. **Initializer Agent (Session 1):** Reads `app_spec.txt`, creates `feature_list.json` with 200 test cases, sets up project structure, and initializes git.

### 6. technique: A pre-tool-use hook parses each shell command into its component commands, blocks any not on an allowlist, runs extra validators for pkill/chmod/init.sh, and blocks when the command cannot be parsed; it layers on an OS sandbox and project-only file permissions.
file: `autonomous-coding/security.py`
>     if not commands:
>         # Could not parse - fail safe by blocking
>         return {
>             "decision": "block",
>             "reason": f"Could not parse command for security validation: {command}",
>         }
file: `autonomous-coding/security.py`
>     for cmd in commands:
>         if cmd not in ALLOWED_COMMANDS:
>             return {
>                 "decision": "block",
>                 "reason": f"Command '{cmd}' is not in the allowed commands list",
>             }
file: `autonomous-coding/client.py`
>     Security layers (defense in depth):
>     1. Sandbox - OS-level bash command isolation prevents filesystem escape
>     2. Permissions - File operations restricted to project_dir only
>     3. Security hooks - Bash commands validated against an allowlist

### 7. finding: Distilling a corpus once into a memory-store wiki and answering from it beat agentic search over raw documents, which took ~4× the tokens and cost per question and scored roughly ten rubric points lower; the README rounds this to roughly five times cheaper.
file: `managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb`
> | agentic search over the raw documents | roughly ten points of rubric score lower | ~4× | ~4× |
file: `managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb`
> Run at full scale in our own testing (same transaction, ~2.7 MB corpus, a judged question battery across a range of system variants), the comparison came out roughly like this — directional figures, not a benchmark:
file: `managed-agents/knowledge-wiki/README.md`
> A query against the finished wiki runs roughly
> five times cheaper than the same question answered by searching the raw
> documents — the notebook measures both and shows the breakeven.
file: `managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb`
> 5. **Treat absence claims as hypotheses.** Every layer — extraction, query, judging, even our own answer keys — made false \"not disclosed\" claims at some point. Verify absences mechanically.
limits: "directional figures, not a benchmark"; one M&A transaction (~2.7 MB corpus); question count, model and trials not stated; README ("roughly five times cheaper") and notebook table (~4×) disagree; building the wiki costs about $35 one-time on the mini tier and the notebook computes a breakeven question count.

### 8. finding: A scheduled daily-brief agent over two Slack channels and two repositories (about 140 messages, 25 pull requests) cost about $1.50 per run on Opus 5 and $1.00 on Sonnet 5; an all-sources-unreadable run cost $0.15 to $0.30, and doubling sources added roughly a third.
file: `managed-agents/daily-brief/README.md`
> - **Cost.** On a busy day (two channels and two repositories with around 140 messages and 25 pull requests between them) a run cost about $1.50 on Claude Opus 5 and about $1.00 on Claude Sonnet 5 in our tests; a run that finds every source unreadable costs $0.15 to $0.30. Doubling the sources added roughly a third, not double. Those tests were run before the default model moved to Claude Sonnet 5.5, and `scripts/run.sh` prints each run's cost, so check your own.
limits: The source says the tests predate the default model moving to Claude Sonnet 5.5; number of runs not stated; one workload shape.

### 9. technique: An unattended agent fails well with config-enforced state: preferences in a read-only memory store, its own state in a read-write store, per-source bookmarks that never move on a failed read, a ledger against repeats, a per-run spend cap, and unreadable sources reported as unreadable rather than empty.
file: `managed-agents/daily-brief/agents/daily-brief/deployment.md`
>   - path: ./memory_store_preferences.yaml
>     access: read_only
>     instructions: The reader's preferences. Re-read them every run. Never write here.
>   - path: ./memory_store_state.yaml
>     access: read_write # set to read_only for a dry run: the agent then posts nothing and prints the brief
file: `managed-agents/daily-brief/agents/daily-brief/deployment.md`
>     amount: "500" # a string, in cents: "500" is $5.00 per run
file: `managed-agents/daily-brief/agents/daily-brief/agent.md`
> A source that fails is noted for the coverage line in step 6 and skipped: keep its bookmark where it was, carry on with the others, and never treat a source you could not read as a source with nothing in it.

### 10. instance: Least-privilege network policy for sandboxed agents is split into a human-signed ceiling, a staging phase that proposes rules from what sessions actually used for a person to merge, and a run phase where every sandbox policy is proved inside the ceiling (unmeasured).
file: `managed-agents/self-hosted-sandboxes/openshell-policy/ARCHITECTURE.md`
> 1. a person decides the **most** access each kind of agent may ever have (its ceiling);
> 2. no sandbox runs a policy that is not **proved** inside that ceiling by OpenShell's prover;
> 3. inside the ceiling, a kind of agent starts with what its sessions were seen to **use**,
>    worked out in staging and merged by a person;
> 4. every step is **recorded**.
file: `managed-agents/self-hosted-sandboxes/openshell-policy/ARCHITECTURE.md`
> | Follows injected instructions, with proposals on (Discover) | The ceiling, and nothing tighter: it can ask for each ceiling rule and be given it. A person reads the diff before any of it reaches other sessions. | Grow, as a control. The "used it" test in promote: the agent decides what it uses. |
