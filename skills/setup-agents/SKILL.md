---
name: setup-agents
description: Install the RH Codex workflow's five separate custom agents into the current project.
---

# Set up RH agents

1. Identify the current project's root and read its `AGENTS.md` or `CLAUDE.md` if present.
2. Resolve `../../scripts/install-agents.py` relative to this `SKILL.md` file. Run `python3 <resolved-script-path> <project-root>`.
3. If an existing agent definition differs, the script stops before writing anything. Show the conflict and ask whether to preserve it or replace it. Pass `--force` only if the user explicitly chooses replacement.
4. Report the installed agent names and ask the user to start a new Codex session so the custom agents can be discovered.
