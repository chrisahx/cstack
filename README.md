# cstack

Personal agent configuration: prompts, agent definitions, and skills. Currently supports Pi.

## Install or update

Install Pi first. Run the same command again whenever you want the latest cstack
and the latest stable [CodeHealth](https://github.com/chrisahx/codehealth) release.
No Git checkout, administrator privileges, or .NET SDK is required.

**Linux / macOS (Bash):**

```bash
curl -fsSL https://raw.githubusercontent.com/chrisahx/cstack/main/install.sh | bash
```

**Windows (PowerShell 5.1 or later):**

```powershell
irm https://raw.githubusercontent.com/chrisahx/cstack/main/install.ps1 | iex
```

The installers support x64 and ARM64. Linux/macOS require Bash, curl, tar,
and either `sha256sum` or `shasum`. Windows uses built-in PowerShell ZIP and
checksum support. Internet access to GitHub is required; release discovery can
fail if GitHub's unauthenticated API rate limit is reached.

### Prefer to inspect before running?

These commands execute code downloaded from GitHub. Alternatively, download and
review the installer first:

```bash
curl -fsSL https://raw.githubusercontent.com/chrisahx/cstack/main/install.sh -o install.sh
# Review install.sh, then:
bash install.sh
```

```powershell
Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/chrisahx/cstack/main/install.ps1 -OutFile install.ps1
# Review install.ps1, then:
& .\install.ps1
```

PowerShell's execution policy may restrict running downloaded script files;
follow your machine's policy rather than changing it automatically.

## What gets installed

The latest `main` archive supplies:

| Source | Destination |
| --- | --- |
| `pi-agent/prompts/` | `~/.pi/agent/prompts/` |
| `pi-agent/agents/` | `~/.pi/agent/agents/` |
| `pi-agent/skills/` (including references and assets) | `~/.pi/agent/skills/` |

`~` means your user home directory, including on Windows. Set
`PI_CODING_AGENT_DIR` before running to use a custom Pi configuration directory.

**Agent definitions require an already-installed, compatible subagent extension**
that discovers `agents/` in your Pi user directory. The installer does not install
Pi or provide the subagent runtime. Restart Pi or use `/reload` after installation;
your subagent extension may require a restart.

CodeHealth is installed only when missing or older than the latest stable release.
An equal or newer version is left alone. Its complete native bundle is installed:

- Linux/macOS: command at `~/.local/bin/codehealth`, using CodeHealth's upstream
  Bash installer and private native-library bundle.
- Windows: command at `~/.local/bin/codehealth/codehealth.exe`, with its DLLs alongside it.

Add `~/.local/bin` (Linux/macOS) or `~/.local/bin/codehealth` (Windows) to your
user `PATH` when prompted, then restart your terminal/Pi. The scripts do not edit
shell profiles or your persistent PATH. Set `CODEHEALTH_INSTALL_DIR` to change the
base install directory; Windows puts its bundle in a `codehealth` subdirectory.
If another CodeHealth command is already on PATH, ensure the desired installation
comes first.

CodeHealth archives are checked against the release's `SHA256SUMS`, and the new
binary and C# native libraries are exercised before replacing its installation.
Checksums detect corrupted downloads, not a compromised GitHub account. The Bash
installer also downloads and executes CodeHealth's upstream installer from `main`.

## Create a project verification skill

The self-contained [create-verification-skill prompt](pi-agent/prompts/create-verification-skill.md)
inspects the application in your current repository and creates
`.agents/skills/verify-<app>/` at that repository's root. The generated skill
contains runnable, project-specific helpers for setup/startup, diagnostics,
real CLI/API/UI scenarios, evidence capture and safe cleanup—not just testing
advice. UI scenarios include screenshots and assertions; CLI scenarios check
outputs, exit codes and side effects. Existing tooling is preferred, including
Playwright and project-supported Aspire/container setup where applicable.

After installing/updating cstack and reloading Pi, run in the target repository:

```text
/create-verification-skill
/create-verification-skill Focus on the admin web app
```

The generator is a Pi prompt template, not an installed skill. Its generated
project skills use portable Agent Skills instructions for both Pi and OpenCode
and live in the shared `.agents/skills/` location. Reload/restart your agent as
needed to discover them. The cstack installer still installs only into Pi's
user configuration; it does not register an OpenCode command.

The generator trials the produced harness against the real application and
reports evidence and uncovered paths. Missing prerequisites or unsafe runtime
access leave a clearly labeled draft, not a passing claim. Future agents use
and extend the generated scenarios for new features. The factory discovers these
repository-local skills during planning and runs applicable workflows against the
final feature commit. Its authorized PR includes a **Verification proof** section
with actual assertions/results, sanitized output and accessible artifact links
when an approved publishing route exists. No local skill means normal checks
continue; applicable failed or blocked verification is not reported as passing.
Proof artifacts remain local unless upload is explicitly authorized or covered
by an already approved repository mechanism. No additional tooling installation
is implied.

## Using the factory

Open Pi in the Git repository you want to work on. The factory needs the
compatible subagent runtime described above, Git, and the project's test tools.
Start or inspect a workflow with:

```text
/factory Implement session validation
/factory status
/factory resume <workflow-id>
```

The **regular workflow** (default) plans automatically, builds tasks in isolated
worktrees, and leaves each task's changes **uncommitted** for review.
Open lazygit in the worktree path provided by the agent, review the files, then
reply `accept T001` or `revise T001 <feedback>`. After acceptance, the orchestrator
commits exactly the reviewed content, obtains independent review, and integrates
into the local feature branch. It does not automatically push or create a PR.
You can say `stop` to stop new actions and later resume the recorded workflow.

### Darkmode

Opt in explicitly for a new workflow, using an objective, GitHub issue or Azure
DevOps work item:

```text
/factory darkmode https://github.com/OWNER/REPO/issues/123
/factory darkmode https://dev.azure.com/ORG/PROJECT/_workitems/edit/123
```

Darkmode skips per-task human acceptance, but retains verification and fresh
independent review. It revises and integrates tasks into a feature branch, runs
final checks, then pushes that branch and creates a PR—**never merging the final
PR automatically**. The final PR is your review/merge gate. Regular mode remains
the default; `/factory resume <workflow-id>` retains the recorded mode and scope.
Mid-workflow mode switching is not supported.

Issue intake and publishing need authenticated, already-installed provider tools
or equivalent harness capabilities: `gh` for GitHub, or Azure CLI with Azure DevOps
support. The agent verifies the code repository, remote and PR target before
building in darkmode; the issue provider need not match the code host. Initial
URL support covers github.com issues and dev.azure.com work items/Repos;
Enterprise, legacy hosts and cross-repository forks require verified support,
not guessed mappings. Tools and credentials are not installed automatically.

Darkmode stops on missing access, unsafe ambiguity, required-check failures it
cannot resolve, or its default limit of **three automatic remediation assignments
per task** after the initial candidate. The limit survives resume/replanning.
It does not fabricate human approval, waive checks, force-push, modify issue
status or enable auto-merge. Local feature completion and PR delivery are reported
separately, so interrupted publishing can resume without rebuilding tasks.

This is a set of agent instructions, not a background service or mechanically
enforced permission system. Execution depends on the active Pi session and
subagent runtime. Existing v1/v2 workflow state needs explicit migration and is
never silently converted to darkmode. Reload/restart Pi after updating the
installed configuration; editing this checkout alone does not update `~/.pi/agent/`.
See the [plan](docs/factory-darkmode-plan.md) and
[validation report](docs/factory-validation.md) for scope and known limitations.

### Validate changes to the factory

Developer checks require Python 3 and Git; they do not contact hosting providers:

```bash
python3 -m unittest discover -s tests -v
```

On Windows use `py -3 -m unittest discover -s tests -v`; POSIX-specific checks are
explicitly skipped there. Static instruction checks, disposable Git tests and
recording CLI stubs are **not** proof of end-to-end agent behavior or live provider
compatibility. Real regular/darkmode workflows and GitHub/Azure PR smoke tests
still require an authorized environment and are not run by this test command.

## Update behavior

- Matching cstack files are **overwritten**, including any local edits.
- New files are added; unrelated files remain untouched.
- Files removed or renamed upstream **remain installed**. There is no ownership
  manifest or automatic cleanup; remove obsolete files manually.
- Skill directories are merged, including all supporting files.
- The stack is downloaded and validated before CodeHealth setup; Pi files are
  copied only after CodeHealth succeeds.
- Installation is not one transaction. A copy failure can leave some Pi files
  updated, and CodeHealth may already have updated. Errors identify the failed
  stage; fix the issue and rerun. No overall success is reported on failure.

