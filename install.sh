#!/usr/bin/env bash
# Install or update cstack for the current user. Safe to invoke through curl | bash.
set -euo pipefail

main() {
  work_dir=''
  phase='preparation'
  trap 'status=$?; [[ -z "$work_dir" ]] || rm -rf -- "$work_dir"; if ((status != 0)); then printf "cstack failed during %s; earlier steps may have completed.\n" "$phase" >&2; fi' EXIT
  trap 'exit 130' INT
  trap 'exit 143' TERM

  fail() { printf 'Error: %s\n' "$*" >&2; exit 1; }
  for tool in curl tar mktemp cp mkdir rm uname bash ls; do
    command -v "$tool" >/dev/null 2>&1 || fail "Required command not found: $tool"
  done
  case "$(uname -s)" in Linux|Darwin) ;; *) fail 'Use install.ps1 for native Windows.' ;; esac
  case "$(uname -m)" in x86_64|amd64|arm64|aarch64) ;; *) fail 'Only x64 and ARM64 are supported.' ;; esac
  command -v sha256sum >/dev/null 2>&1 || command -v shasum >/dev/null 2>&1 ||
    fail 'CodeHealth requires sha256sum or shasum.'

  local agent_dir="${PI_CODING_AGENT_DIR:-${HOME:?HOME must be set}/.pi/agent}"
  local bin_dir="${CODEHEALTH_INSTALL_DIR:-$HOME/.local/bin}"
  local source_dir release_url version current='' kind
  work_dir="$(mktemp -d)"
  phase='stack download'
  printf 'Downloading cstack (main)...\n'
  curl -fsSL https://github.com/chrisahx/cstack/archive/refs/heads/main.tar.gz -o "$work_dir/cstack.tar.gz"
  tar -xzf "$work_dir/cstack.tar.gz" -C "$work_dir"
  source_dir="$work_dir/cstack-main/pi-agent"
  for kind in prompts agents skills; do
    [[ -d "$source_dir/$kind" ]] || fail "Downloaded stack is missing pi-agent/$kind."
    [[ -n "$(ls -A "$source_dir/$kind")" ]] || fail "Downloaded pi-agent/$kind is empty."
  done

  phase='CodeHealth installation/update'
  release_url="$(curl -fsSL -o /dev/null -w '%{url_effective}' https://github.com/chrisahx/codehealth/releases/latest)"
  version="${release_url##*/}"
  [[ "$version" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || fail 'Cannot determine the latest stable CodeHealth version.'
  # Prefer our installation; also recognize an existing command on PATH.
  local command_path="$bin_dir/codehealth"
  if [[ ! -x "$command_path" ]]; then command_path="$(command -v codehealth || true)"; fi
  if [[ -n "$command_path" ]]; then current="$("$command_path" --version 2>/dev/null || true)"; fi
  if [[ "$current" =~ ([0-9]+)\.([0-9]+)\.([0-9]+) ]]; then
    current="${BASH_REMATCH[0]}"
  else
    current=''
  fi
  # Compare numeric components without requiring GNU sort (macOS ships BSD tools).
  local install_needed=1 latest_major latest_minor latest_patch cur_major cur_minor cur_patch
  if [[ -n "$current" ]]; then
    IFS=. read -r latest_major latest_minor latest_patch <<< "${version#v}"
    IFS=. read -r cur_major cur_minor cur_patch <<< "$current"
    if ((10#$cur_major > 10#$latest_major ||
        (10#$cur_major == 10#$latest_major && 10#$cur_minor > 10#$latest_minor) ||
        (10#$cur_major == 10#$latest_major && 10#$cur_minor == 10#$latest_minor && 10#$cur_patch >= 10#$latest_patch))); then
      install_needed=0
    fi
  fi
  if ((install_needed)); then
    curl -fsSL https://raw.githubusercontent.com/chrisahx/codehealth/main/install.sh -o "$work_dir/codehealth-install.sh"
    bash "$work_dir/codehealth-install.sh" --version "$version" --install-dir "$bin_dir"
    "$bin_dir/codehealth" --version
  else
    printf 'CodeHealth %s is already current (latest: %s).\n' "$current" "$version"
  fi

  phase='Pi configuration copy'
  for kind in prompts agents skills; do
    mkdir -p -- "$agent_dir/$kind"
    cp -R "$source_dir/$kind/." "$agent_dir/$kind/"
  done
  printf 'Installed/updated cstack in %s\n' "$agent_dir"
  printf 'Restart Pi or use /reload. Agent definitions require a compatible subagent extension.\n'
  if [[ -x "$bin_dir/codehealth" ]]; then
    case ":${PATH:-}:" in
      *":$bin_dir:"*) ;;
      *) printf 'For CodeHealth, add this directory to PATH: %s\n' "$bin_dir" ;;
    esac
  fi
}

main "$@"
