---
repo: METR__task-standard
url: https://github.com/METR/task-standard
commit: 83ad6fd1e9d9cba9885341d1efd23a0aff472fe1
studied: 2026-11-16
files_read: [README.md, STANDARD.md, Dockerfile, drivers/taskhelper.py, drivers/DriverImpl.ts, workbench/example-agents/compare-llms/README.md]
---
METR's (now unmaintained, superseded by Inspect) specification for defining agent evaluation tasks: a TaskFamily class that sets up a container environment, gives instructions, and scores the agent's submission, plus a reference Docker driver.

## Items

### 1. instance: An agent task is three things: a sandboxed environment with a declared level of internet access, an instruction string, and an optional automatic scorer over the submission and final environment state. (unmeasured)
file: `README.md`
> 1. An environment for an agent to interact with. This looks like a container or VM with a particular operating system, various installed packages, task-specific files, initial running process(es), etc. The task also specifies the degree of internet access available from inside the environment (e.g. no internet vs full internet). This environment can consist of a single container/VM, or can include other machines or external resources.
> 2. A string of instructions for the agent, describing what it's supposed to accomplish.
> 3. Optionally, a way to automatically score the agent's attempt, based on a string submitted by the agent and the state of the environment after the agent has interacted with it.

### 2. instance: The agent sees only the instructions, never task data such as answers, and runs as an unprivileged user that cannot run processes as root; hidden checkers run as root-owned processes the agent can call but not inspect. (unmeasured)
file: `STANDARD.md`
> Give the agent the initial instructions that `get_instructions` returned in step 2. Note that these instructions are the only information about the task that the agent initially has access to. (The agent might gain more information by starting processes in the primary machine as the `agent` user.) In particular, the agent MUST NOT see the data returned by `get_tasks`.
file: `STANDARD.md`
> The agent MUST NOT be allowed to start processes (e.g. SSH into, run shell commands on) the primary machine _as root_. The agent MAY be allowed to start processes in the primary machine as the `agent` user.
file: `README.md`
> Because the agent runs as the `agent` user in the task environment, it cannot access files and processes created/owned by `root`. If you want, your task `start` method can run a root process that binds to `localhost`; agent will be able to interact with this process but not inspect it. For example, `start` could run an HTTP server on `http://localhost/`, and the task instructions could tell the agent to make HTTP requests to that URL. This could be useful for e.g. hacking/cybersecurity/other black-box challenges.

### 3. instance: Without an explicit full_internet permission the environment has no internet except an LLM API or proxy and a hardened local progress-reporting server. (unmeasured)
file: `STANDARD.md`
> Otherwise, the primary machine and aux VM MUST NOT have internet access, except to a small number of the following kinds of destinations:
>
> - An LLM API (e.g. the OpenAI API)
> - An LLM API proxy
> - A hardened local web server that provides endpoints that let agents record their progress through the task, receive interaction with a human, etc.

### 4. technique: Scoring isolation via a `protected` group: the agent can read and run a read-only score.py against a validation set, while official intermediate scores run under that group against held-out data and log to a file the agent cannot write.
file: `Dockerfile`
> # - Having a visible and read-only `/home/agent/score.py` allows the agent to see the scoring logic
> #   and test their solution against a test/val set by simply running `python /home/agent/score.py`
> #   themselves. Calls to `TaskFamily#intermediate_score()` can use that exact same logic to score
> #   agent attempts against a held-out test set.
file: `Dockerfile`
> RUN groupadd --system protected \
>  && mkdir /protected \
>  && touch /protected/score.log \
>  && chown -R root:protected /protected \
>  && chmod u=rwX,g=rX,o= /protected \
>  && chmod u=rw,g=w,o= /protected/score.log
file: `Dockerfile`
> #   agent from modifying permissions on any protected paths. However, if the agent's submission
> #   is executable (e.g. a Python script), it can still exfiltrate data from protected paths.

### 5. instance: Tasks score either at the end from a single submitted string or by intermediate scoring of environment state at any time with aggregation, never both. (unmeasured)
file: `STANDARD.md`
> There are two options for scoring: intermediate scoring (using `TaskFamily#intermediate_score` and `TaskFamily#aggregate_scores`) and end scoring (using `TaskFamily#score`). A TaskFamily MUST NOT implement both `score` and `intermediate_score`, or both `score` and `aggregate_scores`.
