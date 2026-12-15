# C# language profile

Use with the shared workflow in `../SKILL.md`. This profile applies to C# in any repository, not a particular .NET template or architecture.

## File identification

Identify changed and new C# source files (normally `.cs`) and inspect their contents. Discover actual solutions, projects, target frameworks, and test projects; do not assume any exist or impose a preferred layering scheme.

## Analysis eligibility and exclusions

Analyze changed/new C# behavioral code for maintainability and cognitive complexity, including behavioral logic embedded in otherwise declarative setup files.

Exclude the following from the CodeHealth analysis/refactoring loop:

- Generated code, migrations, and model snapshots.
- Test cases. Continue to write, review, and run tests as required by the task.
- Declarative configuration and composition-root code: EF Core `IEntityTypeConfiguration<T>` mappings, DI registrations, startup/middleware wiring, route declarations, and similar setup code. Preserve cohesive fluent mappings, formatting, ordering, and behavior even above line-count targets.

Classify by contents, not filenames alone. A service named `Configuration` is not automatically exempt; behavioral logic in `Program.cs` is not automatically excluded. For mixed behavioral/declarative files, inspect the findings and act only on eligible behavior; do not metric-refactor excluded sections or claim they received full analysis coverage. If file-level analysis cannot yield useful behavioral measurements, report that limitation.

Exclusion from this loop does not exempt code from builds, tests, or correctness review. Markdown-only changes do not require C# analysis.

## CLI invocation

Analyze eligible changed files together:

```sh
codehealth analyze --language csharp --format json -- src/Foo.cs src/Bar.cs
```

Replace the example paths with actual files and quote paths as needed. When comparison with existing source is useful, add `--compare-against <relevant-source-directory>` before `--`; use a bounded, relevant directory rather than the whole repository by default. Include newly extracted eligible files on subsequent passes.

If `codehealth` is unavailable or the installed version does not support this invocation, report the blocker. Do not silently install/upgrade it or guess replacement flags.

## Result interpretation

Warnings and syntax findings can return exit code **0**. Read the JSON and inspect:

- `results[].analysis.findings`.
- `results[].analysis.functions[].findings`.
- Syntax diagnostics and metric availability.
- The top-level `duplication` report.

Check that results account for the requested files. Unsupported/incomplete measurements, syntax errors, missing results, or an incompatible output format are not a clean pass. Validate duplication findings against the actual code; repeated declarations are not automatically a useful shared abstraction.

## Verification guidance

Discover repository-supported build and test commands, for example documented `dotnet build`/`dotnet test` targets or repository scripts. Use actual solution/project paths and required environment setup; examples are not a mandate to run commands that do not fit the repository. Do not assume test projects exist, invent fixtures, require a separate application/Core layer, or rewrite unresolved template tokens to force raw template source to build.

Run relevant builds and existing tests for the baseline, after implementation, and after each refactoring pass as directed by the shared workflow. Report unavailable environments and pre-existing failures separately from regressions.
