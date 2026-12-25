# agents-workflow-codex

This repository is a Codex plugin and its own local marketplace.

- `skills/*/SKILL.md` and `agents/*.toml` are native Codex source files. Edit them here; they do not sync changes back to the Claude plugin.
- Keep the workflow project-agnostic. The target project's `AGENTS.md` / `CLAUDE.md` and ADRs take precedence.
- The custom agents are installed into a target project by `scripts/install-agents.py`. Do not overwrite an existing different agent definition without the user's approval.
- Bump `version` in `plugin.json` for a plugin release.
- Run `python3 -m unittest discover -s tests` and test a local marketplace install before publishing.
