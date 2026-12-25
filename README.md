# agents-workflow-codex

A Codex plugin for test-first feature work. It has its own Codex skills and five separate custom agents: `ba`, `devil`, `tester`, `developer`, and `reviewer`.

The workflow is: request → specification → approved plan and test list → RED → GREEN → REFACTOR → VERIFY → review. Project `AGENTS.md`, `CLAUDE.md`, and ADRs take precedence.

## Install

From a checkout, install the plugin and its agents into a project with one command:

```sh
./install.sh /path/to/project
```

The script registers this checkout as a local marketplace, installs the plugin, and copies the five TOML agents to the project's `.codex/agents/` directory. Start a new Codex session after installation.

If you install the plugin from GitHub instead, run its `setup-agents` onboarding skill in each project:

```sh
codex plugin marketplace add Rilong/agents-workflow-codex
codex plugin add rh-codex@rh-codex-local
```

`install.sh` refuses to overwrite a different existing agent definition. Review the conflict before using `--force`. The setup skill calls the same script with `--agents-only` so it does not change your marketplace configuration.

## Develop locally

Run `./install.sh /path/to/test-project` from your checkout, then start a new Codex session in that project.

The plugin contains native Codex skill and agent files. It does not read or modify the Claude plugin repository. The Claude TDD hook is not included: Codex agent files describe each role's write scope, while the project's permission policy controls enforcement.

## Source

This repository began as a Codex adaptation of [Rilong/agents-workflow](https://github.com/Rilong/agents-workflow). The two repositories are independent; changes to one do not update the other.
