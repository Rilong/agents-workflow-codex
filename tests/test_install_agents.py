import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("install_agents", ROOT / "scripts/install-agents.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InstallAgentsTest(unittest.TestCase):
    def test_installs_five_agents_and_reinstall_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = pathlib.Path(temporary)
            names = MODULE.install(project)
            self.assertEqual(names, ["ba", "developer", "devil", "reviewer", "tester"])
            agent_files = sorted((project / ".codex/agents").glob("*.toml"))
            before = {path.name: path.read_bytes() for path in agent_files}
            self.assertEqual(MODULE.install(project), names)
            self.assertEqual({path.name: path.read_bytes() for path in agent_files}, before)

    def test_conflict_stops_before_writing_other_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = pathlib.Path(temporary)
            agents = project / ".codex/agents"
            agents.mkdir(parents=True)
            (agents / "ba.toml").write_text("custom = true\n")
            with self.assertRaisesRegex(ValueError, "nothing was changed"):
                MODULE.install(project)
            self.assertEqual([path.name for path in agents.iterdir()], ["ba.toml"])
            self.assertEqual((agents / "ba.toml").read_text(), "custom = true\n")
            MODULE.install(project, force=True)
            self.assertEqual(len(list(agents.glob("*.toml"))), 5)
            self.assertNotEqual((agents / "ba.toml").read_text(), "custom = true\n")


if __name__ == "__main__":
    unittest.main()
