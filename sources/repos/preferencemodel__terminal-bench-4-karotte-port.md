---
repo: preferencemodel__terminal-bench-4-karotte-port
url: https://github.com/preferencemodel/terminal-bench-4-karotte-port
commit: f97a390a7b7488660a97e8f99d9a63a89bd62eb0
studied: 2026-11-16
files_read: [README.md, sound-change-cascade/src/environment/system_prompts.py, sound-change-cascade/src/environment/grading.py, sound-change-cascade/src/environment/check_permissions.py, sound-change-cascade/src/environment/__init__.py, sound-change-cascade/src/environment/tasks/sound_change_cascade/__init__.py]
---
A port of 65 Terminal-Bench 4.0 tasks into self-contained Karotte evaluation environments, each with its own sandbox setup, agent system prompt and grader. It reports no scores, only how the benchmark was run.

## Items

### 1. technique: Grader runs in a separate subprocess with a 120 s timeout and 4 GiB address-space cap; timeout, crash or oversized result scores 0, and grader metadata over 256K chars is truncated.
file: `sound-change-cascade/src/environment/grading.py`
> GRADER_TIMEOUT_S = 120
> GRADER_MEMORY_BYTES = 4 * 1024**3
file: `sound-change-cascade/src/environment/grading.py`
>         except subprocess.TimeoutExpired:
>             out = {
>                 "score": 0.0,
>                 "metadata": {"error": f"Grading timed out after {timeout_s}s."},
>             }
file: `sound-change-cascade/src/environment/grading.py`
> MAX_RESULT_BYTES = 64 * 1024 * 1024
> MAX_METADATA_CHARS = 256 * 1024

### 2. technique: Before grading, every process owned by the agent's unprivileged UID is killed, and agent-produced code is re-run under grading demoted to that UID in its own session, killed by process group on timeout.
file: `sound-change-cascade/src/environment/grading.py`
> def reap_student() -> None:
>     if os.geteuid() != 0:
>         return
>     from karotte import kill_processes
file: `sound-change-cascade/src/environment/grading.py`
>     def preexec() -> None:
>         os.setsid()
>         cap()
>         if demote is not None:
>             demote()

### 3. technique: The agent runs as a separate "student" user; shared task data is read-only (files 0444, dirs 0555, sticky-bit parent), and a startup check verifies the agent cannot write or delete there.
file: `sound-change-cascade/src/environment/check_permissions.py`
> # Test 5: Student user CANNOT write to shared directory
> echo "Running test 5: Cannot write to shared"
> if runuser -u student -- touch {SHARED_DATA_DIR}/illegal.txt 2>/dev/null; then
file: `sound-change-cascade/src/environment/check_permissions.py`
> echo "Running test: All files under /workdir/shared have mode 0444"
file: `sound-change-cascade/src/environment/check_permissions.py`
> echo "Running test: All subdirectories under /workdir/shared have mode 0555"

### 4. instance: Evaluation system prompt states there is no human in the loop and forbids asking for permission or waiting for user selection, with a per-run override hook (unmeasured).
file: `sound-change-cascade/src/environment/system_prompts.py`
> IMPORTANT: You are operating in a fully automated evaluation environment with NO human in the loop.
> - Make all decisions autonomously - never ask for permission, confirmation, or input

### 5. instance: Each task declares its own CPU, memory and disk; the agent's memory limit is the task's memory minus 1 GiB reserved for the harness, enforced by a watchdog on docker/podman (unmeasured).
file: `README.md`
> The agent's memory limit is the task's memory minus 1 GiB, which Karotte keeps for itself.
file: `README.md`
> On docker and podman, Karotte enforces the limits with a watchdog instead of the kernel.
