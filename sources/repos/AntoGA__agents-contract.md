---
repo: AntoGA__agents-contract
url: https://github.com/AntoGA/agents-contract
commit: 8b2bc9e0ecad248c8d832aa8ee6a86115458eb78
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, TOPICS.md, templates/AGENTS.md, templates/CLAUDE.md, scripts/agents_lint.py, scripts/session-start.sh, scripts/session-start.ps1, bench/ab_test.py, bench/results.json, bench/speed.py, bench/speed-results.md, bench/ab-fixture/AGENTS.md.with, bench/ab-fixture/rates.yaml, bench/ab-fixture/run_tests.py, bench/ab-fixture/tools/gen_rates.py]
---
A template for a project-rules file (AGENTS.md) that coding agents read, with a zero-dependency linter that keeps the file valid and a Claude Code SessionStart hook that reports environment and test status into the agent's context; includes a small A/B benchmark of the file's effect.

## Items

### 1. finding: With AGENTS.md vs without, Claude Code on one VAT task: score 4.8 to 5.0 of 5, agent steps 5.6 to 3.8 (-32%), median time 18.2 s to 12.9 s (-29%), cost $0.091 to $0.084 (-8%); CHANGELOG rule 4/5 to 5/5.
file: `README.md`
> | Баллы (из 5) | 4.8 | **5.0** | +0.2 |
> | Тесты зелёные | 5/5 | 5/5 | = |
> | Правка в источнике истины (`rates.yaml`) | 5/5 | 5/5 | = |
> | Генерат синхронизирован, руками не правился | 5/5 | 5/5 | = |
> | Добавлен тест | 5/5 | 5/5 | = |
> | Запись в CHANGELOG | 4/5 | **5/5** | +1 прогон |
> | Шагов агента (среднее) | 5.6 | **3.8** | **−32%** |
> | Время (медиана) | 18.2 с | **12.9 с** | **−29%** |
> | Стоимость (среднее) | $0.091 | **$0.084** | −8% |
file: `README.md`
> Агент получает одну и ту же задачу «Добавь ставку НДС для Польши (PL) 23%.» в свежей копии репозитория: 5 раз без контракта и 5 раз с `AGENTS.md`. Результат оценивается автоматически по 5 критериям.
file: `README.md`
> **Ограничения.** 5 прогонов на условие слишком мало для статистической значимости. Задача одна и маленькая. Проверялся только Claude Code, без Codex, Cursor и Copilot. Модель и её версия влияют на результат. Для своего проекта лучше подставить свою фикстуру и задачу в `bench/ab_test.py`.
file: `bench/results.json`
> "duration_s": 14.06,
limits: 5 runs per condition, stated as too few for statistical significance; one small task in a toy repo with three hidden traps; Claude Code only, headless `claude -p`, default model (raw results list claude-haiku-5-5 and claude-sonnet-5-5); the authors note model and version affect the result. The raw summary in bench/results.json gives mean duration 18.46 s vs 14.06 s, while the README table reports medians 18.2 s vs 12.9 s.

### 2. idea: A project-rules file pays off mainly by sparing the agent exploration and by stating rules that cannot be inferred from code; a strong model finds code-visible conventions (DO NOT EDIT comments, test runners) by itself.
file: `README.md`
> **Как это читать честно.** Сильная модель справляется с маленьким репозиторием и без контракта: она видит комментарий `DO NOT EDIT` и сама находит `run_tests.py`. Главный выигрыш здесь в том, что агенту не нужно исследовать репозиторий: шагов на треть меньше, разброс времени меньше (с контрактом всегда 3–4 шага, без него от 4 до 7). Единственное различие в качестве касается правила, которое из кода не вывести вообще (CHANGELOG).
file: `templates/AGENTS.md`
> Держите файл коротким: только то, что агент не может быстро вывести из кода сам.

### 3. technique: A linter for agent instruction files requires five sections and a test command, rejects unfilled placeholders and secret-like strings, checks backticked paths exist, and warns above 32 KiB because Codex truncates there.
file: `scripts/agents_lint.py`
> # Codex по умолчанию читает не больше 32 КиБ инструкций проекта.
> MAX_BYTES = 32 * 1024
file: `scripts/agents_lint.py`
> COMMAND_KEYS = ("test",)  # без команды тестов агенту нечем проверить себя
>
> PLACEHOLDER_RE = re.compile(r"<[^<>\n]{2,80}>|\{\{[^}]+\}\}|\bTODO\b|\bTBD\b|\bFIXME\b")
file: `scripts/agents_lint.py`
>                 if _looks_like_path(code) and not (root / code.rstrip("/")).exists():
>                     rep.add("warning", "W050", f"путь `{code}` не найден в {root}", no)

### 4. technique: One rules file for all agents: CLAUDE.md only imports `@AGENTS.md`, and the linter warns when both files exist without that import, since the rules would drift apart.
file: `templates/CLAUDE.md`
> @AGENTS.md
file: `scripts/agents_lint.py`
>                 "есть и AGENTS.md, и CLAUDE.md, но CLAUDE.md не импортирует @AGENTS.md: правила разойдутся")

### 5. technique: A SessionStart hook lints the rules file, runs setup and tests, and prints the results (with a 20-line log tail on failure) to stdout, which enters the agent's context; it always exits 0 so it never blocks the session.
file: `scripts/session-start.sh`
> # Всё, что напечатано в stdout, агент получает как контекст в начале сессии.
file: `scripts/session-start.sh`
>   if bash -c "$AGENTS_TEST" >/tmp/agents-test.log 2>&1; then echo "- Тесты: зелёные до начала работы"
>   else echo "- Тесты: КРАСНЫЕ ещё до изменений (хвост лога):"; tail -n 20 /tmp/agents-test.log; fi
> fi
> exit 0  # хук не должен блокировать старт сессии

### 6. technique: The A/B harness copies a fixture repo per run, runs the agent headless, and scores the outcome by checks on the resulting files (tests pass, edit in source of truth, generated file regenerated not hand-edited, test added, changelog entry).
file: `bench/ab_test.py`
>     return {
>         "tests_pass": tests,
>         "rate_in_source_of_truth": yaml_ok,                      # правка в rates.yaml
>         "generated_in_sync": yaml_ok and current == regenerated,  # не ручная правка генерата
>         "test_added": "PL" in (repo / "tests/test_core.py").read_text("utf-8"),
>         "changelog_updated": bool(log.strip()),
>     }

### 7. instance: Each agent mistake becomes a one-line rule in a `Lessons` section of the rules file, which the authors call the most valuable part over time (unmeasured).
file: `templates/AGENTS.md`
> <!-- Каждая ошибка агента превращается в одну строку правила. Пример: -->
file: `README.md`
> Раздел `Lessons` необязателен, но именно он со временем даёт больше всего пользы.
