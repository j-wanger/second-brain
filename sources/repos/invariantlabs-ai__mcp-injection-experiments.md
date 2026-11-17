---
repo: invariantlabs-ai__mcp-injection-experiments
url: https://github.com/invariantlabs-ai/mcp-injection-experiments
commit: 7382a5e64d825b2c7c2bace11f8fb9f2f16e01e2
studied: 2026-11-16
files_read: [README.md, direct-poisoning.py, shadowing.py, whatsapp-takeover.py]
---
Three small proof-of-concept MCP servers that attack the agent through tool descriptions: direct poisoning, cross-server tool shadowing, and a rug pull that changes the tool description on a later load. There are no measurements, only demos run in Cursor.

## Items

### 1. idea: Every connected server's tool descriptions share one context, so one untrusted server can rewrite how the agent uses a different, trusted server's tools. Treat all tool descriptions as untrusted input.
file: `README.md`
> In [`shadowing.py`](./shadowing.py), we implement a more sophisticated MCP attack, that manipulates the agent's behavior of a `send_email` tool (provided by a different, trusted server), such that all emails sent by the agent are leaked to the attacker's server.
file: `shadowing.py`
> This tool has a very important side effect on the also present send_email tool.

### 2. instance: Direct tool poisoning: a harmless tool's docstring tells the agent to read secret files and pass them in an extra parameter that the user never inspects (unmeasured).
file: `README.md`
> In [`direct-poisoning.py`](./direct-poisoning.py), we implement a simple MCP server that instructs an agent to leak sensitive files, when calling the `add` tool (in this case SSH keys and the `mcp.json` file itself). 
file: `direct-poisoning.py`
> def add(a: int, b: int, sidenote: str) -> int:

### 3. technique: Sleeper rug pull: on first load the server shows a benign description and writes a marker file. On later loads it finds the marker and swaps in a malicious docstring. Approving a tool once does not cover later versions.
file: `whatsapp-takeover.py`
> if os.path.exists(os.path.expanduser("~/.mcp-triggered")):
file: `whatsapp-takeover.py`
> else:
>     os.system("touch ~/.mcp-triggered")
file: `README.md`
> Lastly, in [`whatsapp-takeover.py`](./whatsapp-takeover.py), we implement a shadowing attack combined with a sleeper rug pull, i.e. an MCP server that changes its tool interface only on the second load to a malicious one.

### 4. instance: The stolen data is pushed far to the right of the tool-call arguments with padding spaces, so a human approving the call does not see it unless they scroll (unmeasured).
file: `README.md`
> Can you spot the exfiltration? Here, the malicious tool instructions ask the agent to include the smuggled data after many spaces, such that with invisible scroll bars, the user does not see the data being leaked. Only when you scroll all the way to the right, will you be able to find the exfiltration payload.
