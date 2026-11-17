---
repo: microsoft__multilspy
url: https://github.com/microsoft/multilspy
commit: 62acb3cf2d7a0746992ca08767d8a4fded402ebb
studied: 2026-11-16
files_read: [README.md, src/multilspy/language_server.py, src/multilspy/language_servers/rust_analyzer/rust_analyzer.py, src/multilspy/language_servers/clangd_language_server/clangd_language_server.py]
---
A Python client library for Language Server Protocol servers across many languages, built for the Monitor-Guided Decoding research on using static analysis to steer code LMs.

## Items

### 1. idea: static analysis from a language server can act as a monitor during decoding, so generated identifiers, argument counts and call orders stay valid in the repository
file: `README.md`
> One such usecase is Monitor-Guided Decoding, where `multilspy` is used to find results of static analyses like type-directed completions, to guide the token-by-token generation of code using an LLM, ensuring that all generated identifier/method names are valid in the context of the repository, significantly boosting the compilability of generated code. MGD also demonstrates use of `multilspy` to create monitors that ensure all function calls in LLM generated code receive correct number of arguments, and that functions of an object are called in the right order following a protocol (like not calling "read" before "open" on a file object).

### 2. technique: partially generated code is analyzed by inserting it into an in-memory file buffer and sending an incremental didChange, which returns the new cursor position for the next completion query
file: `src/multilspy/language_server.py`
> file_buffer = self.open_file_buffers[uri]
>         file_buffer.version += 1
>         change_index = TextUtils.get_index_from_line_col(file_buffer.contents, line, column)
>         file_buffer.contents = (
>             file_buffer.contents[:change_index] + text_to_be_inserted + file_buffer.contents[change_index:]
>         )
>         self.server.notify.did_change_text_document(

### 3. technique: completion queries wait for a readiness event, retry up to 30 times while the server reports incomplete results, drop keyword items and deduplicate
file: `src/multilspy/language_server.py`
> for _ in range(30):
>                 await self.completions_available.wait()
file: `src/multilspy/language_server.py`
> if not response["isIncomplete"]:
>                     break
file: `src/multilspy/language_server.py`
> items = [item for item in response if item["kind"] != LSPTypes.CompletionItemKind.Keyword]
file: `src/multilspy/language_servers/rust_analyzer/rust_analyzer.py`
> async def check_experimental_status(params):
>             if params["quiescent"] == True:
>                 self.server_ready.set()
