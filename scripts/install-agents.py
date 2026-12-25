#!/usr/bin/env python3
"""Install the bundled RH Codex agents into one project."""

from __future__ import annotations

import argparse
import pathlib
import shutil


AGENTS = pathlib.Path(__file__).resolve().parents[1] / "agents"


def install(project: pathlib.Path, force: bool = False) -> list[str]:
    if not project.is_dir():
        raise ValueError(f"project directory does not exist: {project}")
    sources = sorted(AGENTS.glob("*.toml"))
    if len(sources) != 5:
        raise ValueError(f"expected five bundled agents in {AGENTS}, found {len(sources)}")
    target_dir = project / ".codex" / "agents"
    conflicts = [source.name for source in sources
                 if (target_dir / source.name).exists()
                 and (target_dir / source.name).read_bytes() != source.read_bytes()]
    if conflicts and not force:
        raise ValueError("different agent definitions already exist: " + ", ".join(conflicts)
                         + "; nothing was changed (use --force only after reviewing them)")
    target_dir.mkdir(parents=True, exist_ok=True)
    for source in sources:
        target = target_dir / source.name
        if not target.exists() or target.read_bytes() != source.read_bytes():
            shutil.copy2(source, target)
    return [source.stem for source in sources]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=pathlib.Path, help="project root containing or receiving .codex/agents")
    parser.add_argument("--force", action="store_true", help="replace differing agent definitions")
    args = parser.parse_args()
    try:
        names = install(args.project.resolve(), force=args.force)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    print("Installed Codex agents: " + ", ".join(names))
    print("Start a new Codex session in the project to load them.")


if __name__ == "__main__":
    main()
