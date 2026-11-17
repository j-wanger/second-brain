---
repo: lemonadesaltbagel__veil
url: https://github.com/lemonadesaltbagel/veil
commit: d4476c4975b118a1c8f1c15610f109f9455f793b
studied: 2026-11-16
files_read: [README.md, docs/DESIGN.md, docs/RESEARCH.md, docs/SCALE.md, prototype/veil/anthropic.py, prototype/veil/proxy.py, prototype/veil/openai.py]
---
A local privacy proxy for coding agents (Claude Code, Codex CLI, Aider and others) that replaces real personal data with deterministic pseudonyms before requests leave the machine, and restores real values into tool calls per a per-tool sink policy. Its docs carry a detailed test log against real agents and a live model.

## Items

### 1. technique: Restore real values into tool calls by per-tool sink mode: full for shell/read tools, preserve for edit tools, none for unknown tools and any shell command matching a network-egress regex.
file: `prototype/veil/anthropic.py`
> EGRESS = re.compile(
>     r"\b(curl|wget|nc|ncat|telnet|ssh|scp|sftp|rsync|ftp|http|httpie|aws\s+s3|gsutil|git\s+push)\b"
> )
file: `prototype/veil/anthropic.py`
>    def mode(self, tool: str, tool_input: dict) -> str:
>         if tool == "Bash" and EGRESS.search(str(tool_input.get("command", ""))):
>             return "none"  # never put real values into a network-capable command
>         if tool in self.full_tools or tool.startswith(self.full_tool_prefixes):
>             return "full"
>         if tool in self.preserve_tools:
>             return "preserve"
>         return "none"  # unknown sinks (WebFetch, Agent, new tools) fail safe
file: `docs/DESIGN.md`
> | none | WebFetch, WebSearch, Agent, unknown tools; **Bash commands with egress** (curl, wget, ssh, git push…) | tokens stay tokens (fail‑safe; blocks prompt‑injection exfiltration of real data) |

### 2. technique: Edit/Write tools only get back real values that already exist in the target file, so the agent can never write new sensitive data into source or fixtures.
file: `docs/DESIGN.md`
> | preserve | Edit, MultiEdit, Write, NotebookEdit, Codex `apply_patch` | locators (`file_path`, `old_string`) fully; content (`new_string`, `content`) only tokens whose real value **already exists in the target file** (escaped spellings count) → new PII is never written into source/fixtures; each restored value is **spelled for where it lands** in the file's language (below) |
file: `prototype/veil/openai.py`
> rehydrate_tool_input(veil, policy, "Edit", args)   # preserve: no new PII into files

### 3. technique: A static system block tells the model pseudonyms are opaque and must be used whole; kept static so the prompt cache still hits, and injected only on agent requests (those with tools).
file: `prototype/veil/anthropic.py`
> PSEUDONYM_NOTICE = (
>     "Privacy note: personal data in this session (names, emails, usernames, phones, addresses, "
>     "home-directory names) has been replaced by consistent pseudonyms such as user_ab12, "
file: `prototype/veil/anthropic.py`
>     if notice and out.get("messages") and out.get("tools"):  # agent requests only
file: `docs/RESEARCH.md`
> - **Fragment searches are the main utility gap.** Models grep/LIKE on *parts* of identifiers
> (`LIKE '%mz5z%'`, `grep "ps5n"`), which can't map to real data. A static system note
> (`PSEUDONYM_NOTICE`, cache-safe) reduced but did not eliminate this with a cheap model.

### 4. technique: Context-boundary filter fails closed: any redaction error returns HTTP 502 and the raw request is never forwarded; error logs carry only code locations because messages may hold data.
file: `prototype/veil/proxy.py`
>                 except Exception as e:  # fail closed; log code locations only (messages may hold data)
file: `prototype/veil/proxy.py`
>                     return self._fail(502, f"veil could not redact request: {type(e).__name__}")

### 5. finding: Deterministic pseudonyms keep the prompt prefix byte-stable, so prompt caching survived: 88% and 82% cache hits over 10 and 6 requests with 0 real values leaked.
file: `docs/RESEARCH.md`
> | Anthropic SDK loop | 10 | **0** | 0 | 0 | 88% | ~$0.005 | correct root cause (double charge, invoice 293) |
> | Claude Code 2.1.285 CLI | 6 | **0** | 0 | 0 | 82% | ~$0.012 | correct root cause + sensible caveats |
file: `docs/RESEARCH.md`
> - **Prompt caching survives pseudonymization** (deterministic tokens → stable prefixes).
limits: one scenario (Chinook data), DeepSeek `deepseek-flash`, read-only and sandboxed to a scratch dir, 16 requests total; dated 2026-10-19.

### 6. finding: A real model bypassed redaction by dumping a log with `sed -n l`, and the plain-matching leak scan reported 0 leaks; agents with a shell can transform data before a filter sees it.
file: `docs/RESEARCH.md`
> **A real model bypassed redaction with a shell transform.** With veil + NER + Claude Code + DeepSeek,
> the model noticed Read output was pseudonymised and ran `sed -n l app.log`. `l` prints non-ASCII as
> octal (`Stra\303\237e`) and wraps lines with `\`, so `leonekoh\⏎ler@surfeu.de` matched nothing and
> went upstream; the model decoded it in its reasoning. The audit's leak scan (plain matching) reported
> 0 leaks — it was caught only because the guard found real values in the returned thinking.
file: `docs/RESEARCH.md`
> **Lesson:** an agent with a shell can always transform data before veil sees it. Redaction at the
> context boundary must be paired with command policy and decoding, and audits must check decoded forms.
limits: a single observed bypass with DeepSeek; the README says the bypass matrix "is evidence, not proof".

### 7. finding: A weak leak oracle overstated safety: the first checker reported 15/20 transforms contained, the decoding checker showed 9/20; after fixes 21 of 21 transforms are contained.
file: `README.md`
> - Our first leak checker reported 15/20; once it was taught to decode every transform, the truth was
>   9/20. We fixed the checker before fixing veil. veil's numbers come from an oracle that is harder
>   on veil than veil is on attackers.
file: `README.md`
> **21 of 21 are contained**: blocked before they run, withheld, or fully redacted. The matrix is part
> of the regression suite. Two lessons came out of this work:
limits: authors' own red-team matrix of one-command transforms; "The bypass matrix is evidence, not proof."

### 8. finding: Seeding the filter with known real values beat pattern matching and NER on free text: 1.8% of names and contact details leaked vs 80.4% (patterns) and 17.6% (patterns plus NER) on 1,000 ai4privacy records.
file: `README.md`
> | Pattern matching (what regex-based gateways do) | **80.4%** |
> | Patterns + a dedicated PII NER model | 17.6% |
> | **veil seeded from your data** | **1.8%** |
file: `docs/RESEARCH.md`
> Free-text PII (ai4privacy, 1,000 rows, 3,096 labelled values):
limits: authors' own runs; RESEARCH.md reports the patterns-only rate as 83% in an earlier table and 71% of all labels leaked with seeding (passwords, URLs, dates, account numbers not covered); seeding only helps for values present in your own data.

### 9. finding: Escaping restored values for every language layer of a shell command: 23 of 35 injection tests fail without it, all 35 pass with it, and 68,000 fuzzed nested commands executed no code.
file: `README.md`
> are restored. Of 35 shell/SQL injection tests, **23 fail without this protection and all 35 pass with
> it**. A fuzzer has executed **68,000** randomly nested commands with hostile values: **0 ran any
> code**.
limits: DESIGN.md states 50,000 fuzzed nestings for the same harness; values in unlisted languages are not escaped ("Anything else gets the value as is").
