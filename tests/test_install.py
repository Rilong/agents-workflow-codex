import os
import pathlib
import subprocess
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
INSTALL = ROOT / "install.sh"


def run(project, *options, env=None):
    return subprocess.run(
        ["bash", str(INSTALL), *options, str(project)],
        text=True,
        capture_output=True,
        env=env,
    )


class InstallTest(unittest.TestCase):
    def test_installs_five_agents_and_reinstall_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = pathlib.Path(temporary)
            first = run(project, "--agents-only")
            self.assertEqual(first.returncode, 0, first.stderr)
            files = sorted((project / ".codex/agents").glob("*.toml"))
            self.assertEqual([path.stem for path in files],
                             ["ba", "developer", "devil", "reviewer", "tester"])
            before = {path.name: path.read_bytes() for path in files}
            second = run(project, "--agents-only")
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual({path.name: path.read_bytes() for path in files}, before)

    def test_conflict_stops_before_writing_other_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = pathlib.Path(temporary)
            agents = project / ".codex/agents"
            agents.mkdir(parents=True)
            (agents / "ba.toml").write_text("custom = true\n")
            blocked = run(project, "--agents-only")
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("nothing was changed", blocked.stderr)
            self.assertEqual([path.name for path in agents.iterdir()], ["ba.toml"])
            replaced = run(project, "--agents-only", "--force")
            self.assertEqual(replaced.returncode, 0, replaced.stderr)
            self.assertEqual(len(list(agents.glob("*.toml"))), 5)
            self.assertNotEqual((agents / "ba.toml").read_text(), "custom = true\n")

    def test_full_install_calls_codex_after_preflight(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = pathlib.Path(temporary)
            project = root / "project"
            project.mkdir()
            binary = root / "bin"
            binary.mkdir()
            calls = root / "calls"
            stub = binary / "codex"
            stub.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$INSTALL_CALLS"\n')
            stub.chmod(0o755)
            env = os.environ.copy()
            env["PATH"] = str(binary) + os.pathsep + env["PATH"]
            env["INSTALL_CALLS"] = str(calls)
            installed = run(project, env=env)
            self.assertEqual(installed.returncode, 0, installed.stderr)
            self.assertEqual(calls.read_text().splitlines(), [
                f"plugin marketplace add {ROOT}",
                "plugin add rh-codex@rh-codex-local",
            ])
            self.assertEqual(len(list((project / ".codex/agents").glob("*.toml"))), 5)


if __name__ == "__main__":
    unittest.main()
