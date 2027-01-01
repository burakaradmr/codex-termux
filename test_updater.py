import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import subprocess
import updater as u


class UpdateTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        for name, val in (("STATE", Path(temp.name)), ("ROOT", Path(temp.name))):
            p = patch.object(u, name, val)
            p.start()
            self.addCleanup(p.stop)
        self.cli = ("1", "2")
        self.repo = ("a"*40, "b"*40)

    def run_menu(self, choice, force=False):
        with patch.object(u, "query"), patch.object(u, "package", return_value=self.cli), \
             patch.object(u, "tools", return_value=self.repo), \
             patch.object(u, "install_tools") as install, patch.object(u.sp, "run") as apt, \
             patch("builtins.input", return_value=choice) as prompt:
            result = u.main(force)
            return result, install, apt, prompt

    def test_enter_installs_exact_versions(self):
        result, install, apt, _ = self.run_menu("")
        self.assertEqual(result, 10)
        install.assert_called_once_with("b"*40)
        self.assertIn("codex=2", apt.call_args.args[0])

    def test_skip_and_expiry(self):
        _, install, apt, _ = self.run_menu("2")
        install.assert_not_called()
        apt.assert_not_called()
        self.run_menu("1")[3].assert_not_called()
        now = u.time.time()
        with patch.object(u.time, "time", return_value=now+72001):
            self.run_menu("2")[3].assert_called_once()

    def test_ignore_is_per_version(self):
        self.run_menu("3")
        (u.STATE/"state.json").write_text(json.dumps(dict(
            json.loads((u.STATE/"state.json").read_text()), checked=0)))
        self.cli = ("1","3")
        _, install, apt, _ = self.run_menu("1")
        install.assert_not_called()
        self.assertIn("codex=3", apt.call_args.args[0])
        self.run_menu("2", True)[3].assert_called_once()

    def test_offline(self):
        with patch.object(u, "query", side_effect=subprocess.CalledProcessError(1,"offline")), \
             patch("builtins.input") as prompt:
            self.assertEqual(u.main(False), 0)
            prompt.assert_not_called()

    def test_server_restart_requires_consent_and_version_change(self):
        with patch.dict("os.environ", CODEX_HOME=str(u.ROOT)), patch.object(u, "query") as query, \
             patch.object(u.sp, "run") as run, patch("builtins.input") as answer:
            u.check_server()
            query.assert_not_called()
            pid = u.ROOT / "app-server-daemon/daemon.pid"
            pid.parent.mkdir()
            pid.touch()
            import time
            time.sleep(.05)
            (u.ROOT / "codex").touch()
            status = dict(status="running", cliVersion="2", managedCodexVersion="2")
            query.return_value = json.dumps(dict(status, appServerVersion="2"))
            u.check_server()
            answer.assert_not_called()
            query.return_value = json.dumps(dict(status, appServerVersion="1"))
            answer.return_value = ""
            u.check_server()
            run.assert_not_called()
            answer.return_value = "y"
            u.check_server()
            run.assert_called_once()
            self.assertEqual(run.call_args.args[0][-1], "restart")
