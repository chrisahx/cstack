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

## Installer tests

Tests use temporary directories and mocked downloads, not your actual Pi setup:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

```powershell
pwsh -NoProfile -File tests/install.Tests.ps1
```

GitHub Actions runs the offline tests on Linux/macOS and Windows (PowerShell 7
and Windows PowerShell 5.1). On Windows it also runs `tests/windows-smoke.ps1`,
which downloads the real CodeHealth release and tests installation/reinstallation
in a temporary directory.
