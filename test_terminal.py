import unittest
from pathlib import Path
from unittest.mock import patch
import terminal


class Shortcuts(unittest.TestCase):
    def test_answer(self):
        md = "## Assistant\n\na\n## User\nb\n## Assistant\n\n~~~\n## User\n~~~\n\n## Activity\nlog"
        self.assertEqual(terminal.last_answer(md), "~~~\n## User\n~~~")
        self.assertEqual(terminal.last_answer("## User\nhello"), "")

    @patch("terminal.notice")
    @patch("terminal.write")
    @patch("terminal.api")
    def test_shortcut_list(self, api, write, notice):
        self.assertEqual(terminal.COMMANDS, (b"/copy", b"/export clipboard", b"/termux"))
        terminal.shortcut(5, b"/termux")
        notice.assert_called_once_with("/copy | /export clipboard | /rc")
        api.assert_not_called()

    @patch("terminal.notice")
    @patch("terminal.api")
    @patch("terminal.select.select", return_value=([5], [], []))
    @patch("terminal.os.read")
    @patch("terminal.write")
    def test_clipboard(self, write, read, select, api, notice):
        md = "# Codex conversation\n## User\n\nsoru\n## Assistant\n\nyanıt"
        def respond(fd, data):
            if data.startswith(b"/export "):
                path = Path(data[8:].decode())
                read.return_value = data
                path.write_text(md)
                self.path = path
        write.side_effect = respond
        with terminal.tempfile.TemporaryDirectory() as home:
            with patch("terminal.Path.home", return_value=Path(home)):
                (Path(home)/".rcd").mkdir()
                for cmd, expected in [(b"/copy", "yanıt"), (b"/export clipboard", md)]:
                    terminal.shortcut(5, cmd)
                    api.assert_called_with("termux-clipboard-set", expected.encode())
                    self.assertFalse(self.path.exists())
