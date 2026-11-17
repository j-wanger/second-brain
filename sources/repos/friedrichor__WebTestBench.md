---
repo: friedrichor__WebTestBench
url: https://github.com/friedrichor/WebTestBench
commit: 04873065bdb0938ed53d809559d4ab473c7ccd31
studied: 2026-11-16
files_read: [README.md, eval/run_agent.py, eval/tools.py, eval/agent/claude_code.py, eval/agent/claude_code_gold.py, eval/prompt/checklist_generation.py, eval/prompt/defect_detection.py, eval/prompt/defect_detection_based_gold.py, eval/prompt/match_item.py, eval/scoring.py, eval/scoring_oracle.py, scripts/run_webtester_cc.sh]
---
WebTestBench is a benchmark (with its evaluation code) for computer-use agents doing end-to-end testing of AI-generated web apps, plus a baseline tester built on the Claude Agent SDK with Playwright MCP. The repo holds no result numbers; those are in the paper.

## Items

### 1. technique: Testing agent split into two stages: first write a binary pass/fail checklist (at most 20 categorized items, 5 turns) from the spec, then execute it in a browser (150-turn cap)
file: `eval/prompt/checklist_generation.py`
> 7. Max 20 items total: Prioritize core requirements. Keep only what is necessary to satisfy the instruction.
file: `eval/agent/claude_code.py`
>         options = self._get_chat_agent_options(max_turns=5)
file: `eval/agent/claude_code.py`
>         # defect detection stage setting
>         self.max_turns = 150

### 2. idea: Ask the testing agent for checks that are specific, binary and debuggable, and include latent constraints (permissions, invalid states), not only happy paths
file: `eval/prompt/checklist_generation.py`
> - **Specific**: Clear action and expected outcome.
> - **Binary**: PASS or FAIL (no ambiguity).
> - **Debuggable**: Failure indicates exactly what's missing.
file: `README.md`
> goes beyond standard functional checks to assess latent logical constraints — nuanced behavioral rules such as permission boundaries and business logic that are often invisible in the interface but critical to software quality.

### 3. technique: Browser agent is limited to an allowlist of Playwright MCP tools with screenshots disallowed, so it verifies via DOM/accessibility snapshots in an isolated headless browser; the prompt states a 100 tool-call budget
file: `eval/agent/claude_code.py`
>             allowed_tools=PlaywrightTools,
>             disallowed_tools=[
>                 "mcp__playwright__browser_take_screenshot",
>             ],
file: `eval/agent/claude_code.py`
>                         "--isolated",
>                         "--headless",
file: `eval/prompt/defect_detection.py`
> - DOM-Only: Do NOT use screenshots or visual validation. Rely on DOM attributes (text, id, class, accessibility roles) for verification.
file: `eval/prompt/defect_detection.py`
> - Limited Budget: The entire execution process must operate within a limited budget of turn/tool-call (max 100 times total). Plan first, and execute with as few operations as possible.
Note: the prompt says 100, the code cap is 150 turns; a run over the cap has its result blanked.
file: `eval/agent/claude_code.py`
>         if num_turns > self.max_turns:
>             self.write_markdown(target_file, "")

### 4. technique: Agent must execute every item and mark anything it could not do as FAIL with a concrete reason, writing bug reports inline in the returned checklist
file: `eval/prompt/defect_detection.py`
> - Integrity: Execute all items; never skip. If an item cannot be done, mark FAIL with a concrete reason (no hallucination).

### 5. technique: Scoring aligns predicted checklist items to human gold items with an LLM (many-to-one, no forced matches); a gold bug no predicted item covers counts as a miss, and any failing matched prediction counts as bug found
file: `eval/prompt/match_item.py`
> 3. Do NOT force matches: if no gold item cleanly aligns, use None.
file: `eval/scoring.py`
>             if pred_ids is None:
>                 if gold_meta["pass"]:  # No bug in gold; uncovered counts as TN.
>                     tn += 1
>                 else:  # Bug in gold; uncovered means miss (FN).
>                     fn += 1
file: `eval/scoring.py`
>             pred_pass = all(pred_items[pred_id]["pass"] for pred_id in pred_ids)

### 6. technique: An oracle variant gives the agent the gold checklist (descriptions only, it infers actions and expectations), separating test-planning errors from test-execution errors
file: `eval/prompt/defect_detection_based_gold.py`
> - Infer Action: Based on the test item description, determine the appropriate user actions needed to test.
> - Infer Expected Behavior: Based on the test item description, determine what the correct/expected behavior should be.
file: `eval/scoring_oracle.py`
>     3. Align predictions to gold items directly by checklist order.
