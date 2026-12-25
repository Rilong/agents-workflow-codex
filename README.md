# agents-workflow-codex

A Codex plugin for test-first feature work. It has its own Codex skills and five separate custom agents: `ba`, `devil`, `tester`, `developer`, and `reviewer`.

The workflow is: request → specification → approved plan and test list → RED → GREEN → REFACTOR → VERIFY → review. Project `AGENTS.md`, `CLAUDE.md`, and ADRs take precedence.

## Install

Add this repository as a marketplace and install the plugin:

```sh
codex plugin marketplace add Rilong/agents-workflow-codex
codex plugin add rh-codex@rh-codex-local
```

Run the plugin's `setup-agents` onboarding skill once in each project. It copies the five TOML files to the project's `.codex/agents/` directory. Start a new Codex session after setup. From a local checkout, you can run the installer directly:

```sh
python3 scripts/install-agents.py /path/to/project
```

The installer refuses to overwrite a different existing agent definition. Review the conflict before using `--force`.

## Develop locally

```sh
codex plugin marketplace add /path/to/agents-workflow-codex
codex plugin add rh-codex@rh-codex-local
```

The plugin contains native Codex skill and agent files. It does not read or modify the Claude plugin repository. The Claude TDD hook is not included: Codex agent files describe each role's write scope, while the project's permission policy controls enforcement.

## Source

This repository began as a Codex adaptation of [Rilong/agents-workflow](https://github.com/Rilong/agents-workflow). The two repositories are independent; changes to one do not update the other.
