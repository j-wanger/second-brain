---
repo: Dicklesworthstone__claude_code_agent_farm
lens: coverage
---
## Items

### instance: Claude Code Agent Farm's cooperating-agents mode keeps a shared active-work registry, per-agent lock files and a completed-work log, built entirely from the prompt with no code; the README claims 20+ agents work without conflicts (unmeasured)
file: `README.md`
> The most sophisticated workflow option transforms the agent farm into a coordinated development team capable of complex, strategic improvements. Amazingly, this powerful feature is implemented entire by means of the prompt file! No actual code is needed to effectuate the system; rather, the LLM (particularly Opus 4) is simply smart enough to understand and reliably implement the system autonomously:
file: `README.md`
> /coordination/
> ├── active_work_registry.json     # Central registry of all active work
> ├── completed_work_log.json       # Log of completed tasks  
> ├── agent_locks/                  # Directory for individual agent locks
> │   └── {agent_id}_{timestamp}.lock
> └── planned_work_queue.json       # Queue of planned but not started work
file: `README.md`
> - **Scales Efficiently**: 20+ agents can work productively without stepping on each other
decision: harness-engineering/8 (supports): Agents coordinate through a shared view of actual claimed and completed work, not messages; here the view is upheld by the prompt alone.
