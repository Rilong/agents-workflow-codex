#!/usr/bin/env bash
# Install the RH Codex plugin and its custom agents into one project.
set -euo pipefail

usage() {
  echo "Usage: $0 [--agents-only] [--force] /path/to/project" >&2
  exit 2
}

agents_only=false
force=false
project_arg=""
for arg in "$@"; do
  case "$arg" in
    --agents-only) agents_only=true ;;
    --force) force=true ;;
    -*) usage ;;
    *)
      [ -z "$project_arg" ] || usage
      project_arg="$arg"
      ;;
  esac
done
[ -n "$project_arg" ] || usage
[ -d "$project_arg" ] || { echo "Project directory does not exist: $project_arg" >&2; exit 1; }

project="$(cd "$project_arg" && pwd -P)"
plugin_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
target="$project/.codex/agents"
agents=("$plugin_root"/agents/*.toml)
[ "${#agents[@]}" -eq 5 ] || { echo "Expected five agent files in $plugin_root/agents" >&2; exit 1; }

# Check all conflicts before changing the project or installing the plugin.
conflicts=()
for source in "${agents[@]}"; do
  destination="$target/$(basename "$source")"
  if [ -e "$destination" ] && ! cmp -s "$source" "$destination"; then
    conflicts+=("$destination")
  fi
done
if [ "${#conflicts[@]}" -gt 0 ] && [ "$force" = false ]; then
  echo "Different agent definitions already exist; nothing was changed:" >&2
  printf '  %s\n' "${conflicts[@]}" >&2
  echo "Review them before rerunning with --force." >&2
  exit 1
fi

if [ "$agents_only" = false ]; then
  command -v codex >/dev/null 2>&1 || { echo "Codex CLI is required to install the plugin." >&2; exit 1; }
  codex plugin marketplace add "$plugin_root"
  codex plugin add rh-codex@rh-codex-local
fi

mkdir -p "$target"
for source in "${agents[@]}"; do
  destination="$target/$(basename "$source")"
  if [ ! -e "$destination" ] || ! cmp -s "$source" "$destination"; then
    cp "$source" "$destination"
  fi
done
echo "Installed Codex agents: ba, developer, devil, reviewer, tester"
echo "Start a new Codex session in $project to load them."
