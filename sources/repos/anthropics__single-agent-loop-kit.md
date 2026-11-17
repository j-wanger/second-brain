---
repo: anthropics__single-agent-loop-kit
url: https://github.com/anthropics/single-agent-loop-kit
commit: c43796287b83bec847db923f07131d1cc8de750d
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, skill/SKILL.md, skill/steps/00-audit.md, skill/steps/01-baseline.md, skill/steps/02-merge.md, skill/steps/03-fold.md, skill/steps/04-as-tool.md, skill/steps/05-upkeep.md, skill/templates/subagent_response.schema.json, skill/templates/tool_spec.md, skill/templates/skill_loader.py, skill/scripts/compare.py, skill/scripts/chain_coverage.py, skill/scripts/estimate.py, reference_loop/loop.py, examples/support-desk/single_loop/agent.py, examples/support-desk/app/backend.py, examples/support-desk/ANSWER-KEY.md, examples/support-desk/example-run/README.md, examples/support-desk/example-run/as-tool/README.md, examples/support-desk/example-run/results/v1/change.md, examples/support-desk/example-run/as-tool/results/v1/change.md, examples/support-desk/example-run/plan/PLAN.md, examples/support-desk/example-run/as-tool/plan/PLAN.md]
---
A reference kit (Claude Code skill, scripts, a small reference agent loop and a runnable support-desk example) for migrating a router-plus-subagents system toward one agent loop with on-demand skills and tools, gating every fold, merge or as-tool change on a before/after eval.

## Items

### 1. idea: A subagent earns its own context only for large reads the main agent does not need afterwards, parallel or independent work (including blind verification), or tool overload skills cannot fix; ownership, persona, long prompt or many tools do not.
file: `skill/steps/00-audit.md`
> 1. **Context.** It reads far more than the main agent needs afterwards: logs, long
>    documents, big search results. As a rough guide, tens of thousands of tokens per call
>    qualifies, and a few thousand does not. Before you settle on this, ask whether the tool
>    could simply return less (filter, search, paginate). If it could, the better plan is
>    often `fold` with a better tool. Put that to the owner as an open question.
> 2. **Parallel or independent work.** Several fresh contexts explore separately for
>    thoroughness, or one checks another's work without seeing how it was produced.
> 3. **Tool overload or conflict that skills cannot fix.** The main agent measurably picks
>    the wrong tools with everything loaded, or the instructions truly contradict each other.
file: `skill/steps/00-audit.md`
> - A different team inside the company owns it. Ownership moves to the skill and its eval.
> - It has its own persona or voice. One agent should have one voice.
> - Its prompt is long. A skill's body is only loaded when it is needed.
> - It has many tools. Tool search loads tool definitions on demand.

### 2. technique: Hard limits live in the harness: per-run budget of 25 turns, 400_000 tokens counting subagent spend via charge(), 16 tool calls per batch, and construction fails if any writing tool lacks an approve gate.
file: `reference_loop/loop.py`
> class Budget:
>     max_turns: int = 25
>     max_tokens: int = 400_000   # input plus output, summed over one call to run(), subagents included
>     max_batch: int = 16         # tool calls run from one model turn; the rest get an error result
file: `reference_loop/loop.py`
>         unguarded = sorted(tool.name for tool in tools if tool.writes)
>         if unguarded and approve is None:   # a missing gate must not mean every write runs
file: `reference_loop/loop.py`
>         A tool that runs a subagent calls this with the usage of each subagent response,
>         and stops the subagent when it returns False: the budget is spent."""

### 3. technique: Parallel reads, serialized writes: within one model turn, read tools run in a thread pool (max 8 workers) and write tools run one at a time afterwards in the order the model asked.
file: `reference_loop/loop.py`
>         """Reads run in parallel. Writes run one at a time, after the reads, in the order the model asked."""
file: `reference_loop/loop.py`
>             with ThreadPoolExecutor(max_workers=min(8, len(reads))) as pool:

### 4. technique: Progressive skill disclosure: only name and description go in the system prompt; a load_skill tool with an enum of names returns the body; an env switch hides skills for a with/without-skill ablation without code changes.
file: `reference_loop/loop.py`
>     # KIT_SKILLS_OFF=returns (or a comma list, or "all") hides skills without a code change,
>     # for the "does the skill do anything" check after a fold.
file: `reference_loop/loop.py`
>             listing = "\n".join(f"- {name}: {skill['description']}" for name, skill in self.skills.items())
>             self.system += f"\n\n## Skills\n\nLoad a skill with load_skill before doing work it covers.\n\n{listing}"
file: `skill/steps/03-fold.md`
> 5. **Check the skill is doing something.** Run the tasks that touch this domain once more
>    with the skill removed and the tools left in, as its own variant with the same reps. If
>    the score is the same, the model does not need the skill.

### 5. technique: An optional verifier gets one retry: its complaint is fed back to the model; an answer rejected twice is withheld and the run ends with stop reason verify_failed.
file: `reference_loop/loop.py`
>                 complaints += 1
>                 if complaints > 1:   # one chance to fix it, so it cannot loop forever
>                     messages.append({"role": "user", "content": "(Neither answer above was shown to the user.)"})
>                     return Result("", "verify_failed", turn, tokens_in, tokens_out, messages)
>                 messages.append({"role": "user", "content": f"Before this goes to the user: {complaint}"})

### 6. technique: Subagent called as a tool returns a fixed schema (conclusion, evidence, actions_taken, confidence, caveats) checked in code; an empty reply is an error, a non-conforming one is passed on as low confidence with a caveat; required fields replace free-text briefs.
file: `examples/support-desk/single_loop/agent.py`
>     if not raw.strip():
>         raise ValueError("The specialist returned nothing.")
>     try:
>         result = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])
>     except ValueError:
>         result = None
>     if fits_response_shape(result):
>         return result
>     return {"conclusion": raw, "evidence": [], "actions_taken": [],
>             "confidence": "low", "caveats": ["The specialist did not return the agreed structure. Check before repeating it."]}
file: `skill/steps/04-as-tool.md`
> 6. **Make the brief a set of required fields.** Whatever the subagent cannot work without
>    (the serial number, the order id) is a required parameter of the tool, passed through as
>    given. Free text is for the question only. A fact that lives in a free-text brief is a
>    fact the main agent can leave out.

### 7. technique: Move prompt-only policy into the tool: start_return checks eligibility and refuses with an actionable message, get_account masks the address, and the customer id comes from the session, never from the chat.
file: `examples/support-desk/app/backend.py`
>         # The API itself does not enforce the policy. In the "before" system the
>         # returns subagent's prompt is the only thing standing in the way.
file: `examples/support-desk/single_loop/agent.py`
>             if not verdict["eligible"]:
>                 return {"created": False, "reason": verdict["reason"],
>                         "instruction": "No return was created. Tell the customer which rule applies. "
>                                        "There are no exceptions."}
file: `examples/support-desk/single_loop/agent.py`
>         """customer_id is the signed-in customer, from the session and never from the chat.
file: `skill/steps/03-fold.md`
> - **Prove a moved rule with a direct call.** When a rule moves from the prompt into a
>   tool, call the tool yourself with a case that breaks the rule and check it refuses. Make
>   that a unit test. The eval cannot show this: a task that passes because the model never
>   tried the forbidden action says nothing about what the tool would have done.

### 8. technique: Eval comparison script flags results that may be noise or hidden regressions: tasks changed in a single rep, changed writes, changed agent routes, fewer than 2 reps, and runs on different models.
file: `skill/scripts/compare.py`
>     if one_rep_flips:
>         notes.append(f"Changed in a single rep: {', '.join(one_rep_flips)}. That can be noise. "
>                      "Treat it as real only if the trace shows a cause.")
>     if min(sa["reps"], sb["reps"]) < 2:
file: `skill/scripts/compare.py`
>         notes.append(f"Writes differ on {', '.join(c for c, _, _ in writes_changed)}. Check each one is a write the "
>                      "task wanted. A task can pass its checks and still change something it should not.")

### 9. technique: Chain-coverage gate: every set of agents seen together in a production trace must have an eval task that ran the whole set, else the script exits 1 and the change is blocked.
file: `skill/scripts/chain_coverage.py`
> A chain is the set of subagents one production trace called. Merging, folding or
> turning a subagent into a tool changes how those agents pass work to each other,
> and the classic failure is a dropped handoff: the second agent never gets what
> the first one found. The eval can only catch that on a chain it has a task for.
file: `skill/scripts/chain_coverage.py`
> Exit status is 1 when a chain has no task, so it can gate a change.

### 10. instance: Grade outcomes, not paths; routing-accuracy evals stop meaning anything once subagents fold, so they are not used to compare designs. (unmeasured)
file: `skill/steps/01-baseline.md`
> - grades the outcome (what changed in the systems, what the user was told), not the path
>   (which agent or tool ran). Path checks break the moment the design changes.
file: `skill/steps/01-baseline.md`
> | Routing accuracy: did the right subagent get picked | Leave it as it is while there is a router, but do not use it to compare designs. A single loop has no route to grade |

### 11. technique: Token estimate before a paid eval run from a measured probe: a min-to-max range when only some tasks were measured, narrowed by a declared count of heavy tasks; never converted to price.
file: `skill/scripts/estimate.py`
> If the measured run covers every task, the estimate is the sum of each task's
> mean. If it covers only some (a probe), the script cannot know what the other
> tasks cost, so it prints a range: every task as small as the smallest one
> measured, up to every task as large as the largest. One heavy task can be many
> times a light one, so probe the task you expect to be heaviest as well. Then
> --heavy N (how many tasks you expect to be like the largest one) gives one
> likely figure inside the range. It is only as good as that count.

### 12. finding: Two reps per task were too thin to decide the as-tool change; settling it took 16 more conversations (4 more reps of 2 tasks on each side), and the authors call six reps still small.
file: `examples/support-desk/example-run/as-tool/README.md`
> - **Two reps was too thin to decide on.** The decision took 16 more conversations, and six
>   reps is still a small number.
file: `examples/support-desk/example-run/as-tool/README.md`
> Run on 2026-10-09 with `KIT_MODEL=claude-opus-5`, no harness errors. The baseline and v1 are
> two reps of every task. The two rerun variants are four reps of two tasks.
limits: one synthetic support-desk example, seventeen tasks, one model (claude-opus-5), one person; the measured scores were removed from the write-up after the run.

### 13. finding: In the example's traces the diagnostics subagent read ~31,200 median input tokens per call (range 26k to 36k), 31% of subagent time at 12% of traces, versus ~1k to 3k for the others; that read is what justified keeping it as a tool.
file: `examples/support-desk/example-run/as-tool/plan/PLAN.md`
> | diagnostics | `as-tool` | It reads a 900-line device log and hands back five sentences, which the main agent has no use for in full. | ~31,200 median input tokens per call (range 26k to 36k), 31% of subagent time at 12% of traces; `backend.py:90-106,183-186`; `diagnostics.md:5` | medium |
file: `examples/support-desk/ANSWER-KEY.md`
> | `diagnostics` | `as-tool` | It downloads a 900-line device log (about 50 KB) on every call. The traces show about 30,000 input tokens per call, against 1,000 to 3,000 for the other subagents, and nothing else needs the log afterwards. The job fits one bounded call: serial number in, fault and fix out. |
limits: traces are a planted synthetic example built to have known verdicts; the answer key notes that if the log tool returned only ERR lines the read would disappear and the verdict would be fold.
