---
repo: benomahony__testdesiderata
url: https://github.com/benomahony/testdesiderata
commit: e0d81c9e903282052455035a9fb67af49023ead2
studied: 2026-11-16
files_read: [README.md, docs/explanation.md, llms.txt, .skills/testdesiderata/SKILL.md, src/testdesiderata/agent.py, src/testdesiderata/mcp_server.py, src/testdesiderata/cli.py]
---
A static linter for Python test files against Kent Beck's 12 Test Desiderata, with an optional LLM reviewer for the two properties static analysis cannot judge, plus an MCP server that serves its docs. Agent angle: how to split a quality check between deterministic rules and an LLM judge.

## Items

### 1. technique: Split a quality check: AST rules cover the mechanically detectable properties (10 of 12), and an LLM judge with a typed output schema reviews only the 2 subjective ones, one call per test function in parallel.
file: `docs/explanation.md`
> testdesiderata covers 10 of the 12 with static rules and the remaining 2 (Inspiring, Writable) via AI review.
file: `src/testdesiderata/agent.py`
> return Agent(
>         "anthropic:claude-sonnet-4-6", output_type=Review, system_prompt=SYSTEM_PROMPT
>     )
file: `src/testdesiderata/agent.py`
> results = await asyncio.gather(*tasks, return_exceptions=True)
>     return [v for r in results if isinstance(r, list) for v in r]

### 2. technique: The LLM judge prompt is scoped to exactly two named properties, gives concrete flag conditions for each, constrains the label to one of two strings, and explicitly allows an empty result for reasonable tests.
file: `src/testdesiderata/agent.py`
> For each issue set `desideratum` to exactly "Writable" or "Inspiring" and write a concise, \
> actionable message. Return an empty violations list for reasonable tests."""

### 3. instance: Deterministic static checks run before tests and need no execution, and their stated blind spots (weak assertions, misleading names, wrong test data) are routed to the LLM reviewer. (unmeasured)
file: `docs/explanation.md`
> The tradeoff is that static analysis cannot detect runtime behavior. It cannot tell whether your mocks accurately model the real system, whether your assertions are actually meaningful given the code under test, or whether your test data covers the important edge cases. That is what the `--ai` reviewer is for.

### 4. technique: The MCP docs server confines resource reads to the docs directory with a lexical is_relative_to check and asserts; the path is never resolved, so "../" segments would pass the check (code shows the guard is weaker than intended).
file: `src/testdesiderata/mcp_server.py`
> path = uri_str.replace("doc://testdesiderata/", "")
>     docs_dir = Path(__file__).parent.parent.parent / "docs"
>     doc_file = docs_dir / path
> 
>     assert doc_file.exists(), f"Documentation file {path} not found"
>     assert doc_file.is_relative_to(docs_dir), "Path must be within docs directory"
