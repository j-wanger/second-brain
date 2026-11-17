---
repo: SWE-agent__SWE-ReX
url: https://github.com/SWE-agent/SWE-ReX
commit: 5c995c365dfb1fd5bc56fda688be5d8538f9931f
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/usage.md, docs/SECURITY.md, CHANGELOG.md, src/swerex/runtime/local.py, src/swerex/runtime/remote.py, src/swerex/runtime/abstract.py, src/swerex/server.py, src/swerex/deployment/docker.py]
---
SWE-ReX is the sandboxed shell-execution layer behind SWE-agent: an agent talks to a `Runtime` interface that drives persistent bash sessions either locally or inside Docker/Modal/Fargate containers through a small authenticated HTTP server.

## Items

### 1. instance: separate agent logic from the execution environment behind one runtime interface, so local and remote sandboxes are swappable without agent code changes (unmeasured)
file: `README.md`
> Whether commands are executed locally or remotely in Docker containers, AWS remote machines, Modal, or something else, your agent code remains the same.
file: `docs/architecture.md`
>    The [`LocalRuntime`][localruntime] has the exact same interface as the [`RemoteRuntime` class][remoteruntime] and it is what actually executes the commands.

### 2. technique: persistent agent shell via pexpect with a sentinel PS1; after each command the exit code is fetched by echoing it between EXITCODESTART/EXITCODEEND markers and parsed by regex
file: `src/swerex/runtime/local.py`
> class BashSession(Session):
>     _UNIQUE_STRING = "UNIQUESTRING29234"
file: `src/swerex/runtime/local.py`
>         self._ps1 = "SHELLPS1PREFIX"
file: `src/swerex/runtime/local.py`
>             _exit_code_prefix = "EXITCODESTART"
>             _exit_code_suffix = "EXITCODEEND"
>             self.shell.sendline(f"\necho {_exit_code_prefix}$?{_exit_code_suffix}")

### 3. technique: agent-issued bash is syntax-checked with `bash -n` before execution, and a failure raises an error carrying bash's stderr instead of hanging the session
file: `src/swerex/runtime/local.py`
>     _unique_string = "SOUNIQUEEOF"
>     cmd = f"/usr/bin/env bash -n << '{_unique_string}'\n{command}\n{_unique_string}"
>     result = subprocess.run(cmd, shell=True, capture_output=True)

### 4. technique: multi-line agent commands are split with bashlex and joined with `;` so one prompt returns; on parser failure a unique terminator string is appended and awaited instead
file: `src/swerex/runtime/local.py`
>         # Running multiple interactive commands by sending them with linebreaks would break things
>         # because we get multiple PS1s back to back. Instead we just join them with ;
>         # However, sometimes bashlex errors and we can't do this. In this case
>         # we add a unique string to the end of the command and then seek to that
>         # (which is also somewhat brittle, so we don't do this by default).

### 5. technique: interactive tools (gdb, ipython) are driven by caller-supplied expect strings, skipping exit-code checks; stuck commands are interrupted with retried SIGINT, then Ctrl-Z plus `kill -9 %1`
file: `src/swerex/runtime/abstract.py`
>     is_interactive_command: bool = False
>     """For a non-exiting command to an interactive program
>     (e.g., gdb), set this to True."""
file: `src/swerex/runtime/local.py`
>         # Fall back to putting job to background and killing it there:
>         try:
>             self.shell.sendcontrol("z")
>             self.shell.expect(expect_strings, timeout=action.timeout)
>             output += self.shell.before
>             self.shell.sendline("kill -9 %1")

### 6. technique: remote sandbox calls retry with exponential backoff plus jitter capped at 5 s, each carrying an X-Request-ID; the server replays the cached last response so a retried command is not re-run
file: `src/swerex/runtime/remote.py`
>         headers["X-Request-ID"] = request_id  # idempotency key for the request
file: `src/swerex/runtime/remote.py`
>                     retry_delay *= 2
>                     retry_delay += random.uniform(0, 0.5)
>                     retry_delay = min(retry_delay, backoff_max)
file: `src/swerex/runtime/remote.py`
>         retry_delay = 0.1
>         backoff_max = 5
file: `src/swerex/server.py`
>     This stores the response of the last request, and is used in retries to return
>     already executed requests.
> 
>     Note that in the case of multiple concurrent clients, idempotency isn't guaranteed.

### 7. technique: sandbox-side exceptions are serialized (class path, message, traceback, extra info) with HTTP 511 and re-raised as the same class on the agent side, so agent code catches identical errors locally and remotely
file: `src/swerex/server.py`
>     """We catch exceptions that are thrown by the runtime, serialize them to JSON and
>     return them to the client so they can reraise them in their own code.
>     """
file: `src/swerex/runtime/remote.py`
>         if response.status == 511:
