---
repo: SleepyWithoutCoffee__CATJudge
url: https://github.com/SleepyWithoutCoffee/CATJudge
commit: 6ff9acb1e83fc7f124e9056809adff6773210e4d
studied: 2026-11-16
files_read: [README.md, reward_manager/catjudge/README.md, reward_manager/catjudge/free_explore/prompts.py, reward_manager/catjudge/free_explore/judge.py, reward_manager/catjudge/llm/openai_compatible_utils.py, tools/doc_generation_prompt.md, tools/generate_project_doc.py]
---
An agent-as-judge toolkit for web projects: an LLM explores a running web app through Playwright on an isolated virtual display, writes a structured bug report and a PASS/NOT_PASS verdict, and optionally a second agent reproduces each reported bug. It reports no evaluation numbers in the repo.

## Items

### 1. technique: Second-pass verifier: after exploration, tear down the session, start a fresh one, and give a separate agent (optionally another model) only the bug report to reproduce each bug and mark it confirmed or rejected
file: `reward_manager/catjudge/free_explore/judge.py`
>     def _run_bug_confirm(self, bug_report: dict) -> None:
>         """Teardown current session, setup fresh env, and run a confirm agent."""
file: `reward_manager/catjudge/free_explore/judge.py`
>         # Inject bug report as first user message (no project doc)
file: `reward_manager/catjudge/free_explore/prompts.py`
>    - **rejected** — You followed the steps but the application behaves correctly (matches `expected_behavior`); the bug is a false positive.
file: `reward_manager/catjudge/free_explore/prompts.py`
> * **Be faithful to the steps.** Do not invent additional interactions beyond what the report describes.

### 2. technique: Every tool result automatically carries a fresh screenshot, and an option strips all but the latest image from the conversation history after each turn
file: `reward_manager/catjudge/free_explore/judge.py`
>         base64_image = self._take_screenshot(self.iter)
file: `reward_manager/catjudge/free_explore/judge.py`
>         if self.enable_last_screenshot_only:
>             self.interaction = remove_images_from_messages(self.interaction, keep_latest_images=1)
file: `reward_manager/catjudge/free_explore/prompts.py`
> A screenshot is automatically captured every turn. You do NOT need to write any screenshot logic yourself.

### 3. technique: Snapshot agent state before each iteration; on an LLM read timeout, restore the conversation to that snapshot and retry, up to a limit of 5
file: `reward_manager/catjudge/free_explore/judge.py`
>                     self._save_snapshot(fields=self.snapshot_fields)
>                     if self._run_one_iteration():
>                         break
file: `reward_manager/catjudge/free_explore/judge.py`
>                         self.readtimeout_cnt["current"] += 1
>                         self._restore_snapshot(target_iter=self.iter, fields=["interaction", "iter", "total_requests.ideal"])
>                         continue
file: `reward_manager/catjudge/free_explore/judge.py`
>         self.readtimeout_cnt = {"current": 0, "limit": 5}

### 4. instance: Judge rubric written into the prompt: judge actual behavior over doc conformance, cap severity of bugs a user cannot perceive, retry an action up to 2 more times before calling it a bug, verdict strictly binary (unmeasured)
file: `reward_manager/catjudge/free_explore/prompts.py`
> * **Do NOT report a bug** solely because the implementation is different from what the documentation describes, as long as the actual implementation works correctly and the user experience is sound.
file: `reward_manager/catjudge/free_explore/prompts.py`
> * **Tolerant of Subtle Bugs**: If a bug is only detectable via code inspection, console, or DOM analysis and is not perceptible to the user, it should be marked as no higher than minor.
file: `reward_manager/catjudge/free_explore/prompts.py`
> * **Retry** — If an action fails, retry up to 2 more times before concluding it's a bug.
file: `reward_manager/catjudge/free_explore/prompts.py`
> Do NOT use PARTIAL_PASS. The verdict is strictly binary: either the application is bug-free (PASS) or it has bugs (NOT_PASS).

### 5. instance: The judge's reference spec is itself agent-generated from the source code, with an instruction to base every claim on actual code (unmeasured)
file: `tools/doc_generation_prompt.md`
> Base every claim on the ACTUAL CODE you see under ``/workspace/src/``. Do not invent features that aren't implemented.
