---
repo: com-lihaoyi__mill
url: https://github.com/com-lihaoyi/mill
commit: 98d1d9adb87fa7dcef827d50e0f7cd325b03ffa1
studied: 2026-11-16
files_read: [AGENTS.md, CLAUDE.md, developer.adoc, changelog.adoc, libs/javalib/src/mill/javalib/JavaModule.scala, core/internal/cli/src/mill/internal/MillCliConfig.scala]
---
Mill is a JVM build tool (Java/Scala/Kotlin). Almost nothing in it concerns agents; two small touches do.

## Items

### 1. technique: A build task unpacks every transitive dependency's source jar into one directory so humans and LLM agents can grep the exact library source the project compiles against.
file: `changelog.adoc`
> * Add `resolvedMvnSources` task to simplify downloading a module's dependencies' source jars
> and unpacking them, for browsing by humans and LLMs {link-pr}/6537[#6537]
file: `libs/javalib/src/mill/javalib/JavaModule.scala`
> def resolvedMvnSources: T[PathRef] = Task {
>     for (jar <- resolvedMvnDeps0(sources = true)()) {
>       val jarName = jar.path.last.stripSuffix(".jar")
>       os.unzip(jar.path, Task.dest / jarName)
>     }

### 2. instance: Agent instruction files hold no content of their own: CLAUDE.md imports the human developer guide and AGENTS.md points to it, adding only an autonomy rule (no questions; iterate test-debug-refactor until ready for review). (unmeasured)
file: `CLAUDE.md`
> @developer.adoc
file: `AGENTS.md`
> Please read developer.adoc
file: `AGENTS.md`
> Please do not ask any questions and continue to work on your assigned task - analyzing the code,
> writing tests, running the tests to ensure they passi, debugging with `println` or `mill.api.Debug`,
