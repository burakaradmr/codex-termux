"""Termux-only interactive shortcuts. Noninteractive Codex bypasses this file."""
import os
import pty
import re
import select
import signal
import subprocess
import sys
import tempfile
import termios
import time
import tty
from pathlib import Path

# The launcher uses Python isolated mode, which excludes the script directory.
if sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from ct_language import msg

COMMANDS = (b"/copy", b"/export clipboard", b"/voice", b"/termux")
PREFIX = Path("/data/data/com.termux/files/usr/bin")


def last_answer(markdown):
    # Headings in fenced samples are not transcript boundaries.
    sections = []
    fence = None
    for line in markdown.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            run = marker[1]
            if not fence:
                fence = run
            elif run.startswith(fence) and not line.strip()[len(run):]:
                fence = None
        if not fence and line.strip() in ("## Assistant", "## User", "## Activity", "## Plan"):
            sections.append((line.strip(), []))
        elif sections:
            sections[-1][1].append(line)
    return next(("".join(lines).strip() for role, lines in reversed(sections)
                 if role == "## Assistant"), "")


def write(fd, data):
    while data:
        data = data[os.write(fd, data):]


def notice(text):
    cols = os.get_terminal_size().columns
    write(1, ("\x1b7\x1b[1;1H\x1b[2K\x1b[7m" + text[:cols-1] + "\x1b[0m\x1b8").encode())


def api(tool, data=b"", timeout=8):
    result = subprocess.run([PREFIX / tool], input=data, capture_output=True,
                            timeout=timeout, check=True)
    if result.stderr or (tool == "termux-clipboard-set" and result.stdout.strip()):
        raise OSError("Termux:API")
    return result.stdout


def shortcut(fd, cmd):
    write(fd, b"\x7f" * len(cmd))
    if cmd == b"/termux":
        notice(msg("/copy | /export clipboard | /voice (dictation) | /rc", "/copy | /export clipboard | /voice (dikte) | /rc"))
        return
    try:
        if cmd == b"/voice":
            notice(msg("Android dictation • Review before sending", "Android diktesi • Metni göndermeden önce kontrol edin"))
            text = api("termux-speech-to-text", timeout=60).decode(errors="replace")
            text = " ".join(re.sub(r"[\x00-\x1f\x7f-\x9f]", " ", text).split())
            if text:
                write(fd, b"\x1b[200~" + text.encode() + b"\x1b[201~")
            return
        with tempfile.TemporaryDirectory(dir=Path.home() / ".rcd") as folder:
            path = Path(folder) / "chat.md"
            write(fd, b"/export " + os.fsencode(path))
            # Only submit after the composer echoes our unique filename.
            # This avoids accepting a startup prompt or an unrelated menu.
            rendered = b""
            limit = time.monotonic() + 3
            while time.monotonic() < limit:
                if select.select([fd], [], [], .1)[0]:
                    chunk = os.read(fd, 65536)
                    if not chunk:
                        return
                    write(1, chunk)
                    rendered = (rendered + chunk)[-65536:]
                    plain = re.sub(rb"\x1b\[[0-9;?]*[a-zA-Z]", b"", rendered)
                    if path.parent.name.encode() in plain and b"chat.md" in plain:
                        break
            else:
                notice(msg("Return to the chat and try again.", "Sohbet ekranına dönün ve yeniden deneyin."))
                return
            time.sleep(.12)
            write(fd, b"\r")
            deadline = time.monotonic() + 10
            while not path.exists():
                if time.monotonic() > deadline:
                    notice(msg("Export failed. Open a conversation first.", "Dışa aktarılamadı. Açık bir sohbet gerekli."))
                    return
                if select.select([fd], [], [], .1)[0]:
                    data = os.read(fd, 65536)
                    if not data:
                        return
                    write(1, data)
                    if b"disabled while a task" in data:
                        notice(msg("Try again after the task finishes.", "Görev tamamlandıktan sonra tekrar deneyin."))
                        return
            markdown = path.read_text()
        text = last_answer(markdown) if cmd == b"/copy" else markdown
        if not text:
            notice(msg("No reply to copy.", "Kopyalanacak yanıt yok."))
            return
        api("termux-clipboard-set", text.encode())
        notice(msg("Copied to the Android clipboard.", "Android panosuna kopyalandı."))
    except (OSError, subprocess.SubprocessError):
        notice(msg("Check the Termux:API app and its permissions.", "Termux:API uygulamasını ve izinlerini kontrol edin."))


def main():
    size = termios.tcgetwinsize(0)
    pid, fd = pty.fork()
    if not pid:
        termios.tcsetwinsize(0, size)
        os.execv(sys.argv[1], sys.argv[1:])
    def resize(*_):
        termios.tcsetwinsize(fd, termios.tcgetwinsize(0))
    signal.signal(signal.SIGWINCH, resize)
    resize()
    old = termios.tcgetattr(0)
    def stop(*_):
        raise SystemExit(1)
    signal.signal(signal.SIGHUP, stop)
    signal.signal(signal.SIGTERM, stop)
    candidate = b""
    try:
        tty.setraw(0)
        while True:
            ready = select.select([0, fd], [], [])[0]
            if fd in ready:
                try:
                    data = os.read(fd, 65536)
                except OSError:
                    break
                if not data:
                    break
                write(1, data)
            if 0 not in ready:
                continue
            data = os.read(0, 65536)
            if not data:
                break
            # Never interpret bracketed pastes or terminal replies as commands.
            if b"\x1b" in data:
                if data == b"\x1b":
                    candidate = b""
                elif b"\x1b[200~" in data or data.startswith(b"\x1b[A"):
                    candidate = None
                write(fd, data)
                continue
            if data.endswith(b"\r") and candidate is not None and candidate + data[:-1] in COMMANDS:
                write(fd, data[:-1])
                shortcut(fd, candidate + data[:-1])
                candidate = b""
                continue
            if data.endswith((b"\r", b"\x03", b"\x15")):
                candidate = b""
            elif candidate is not None:
                candidate += data
                if not any(cmd.startswith(candidate) for cmd in COMMANDS):
                    candidate = None
            write(fd, data)
    finally:
        termios.tcsetattr(0, termios.TCSADRAIN, old)
        os.close(fd)
    return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1])


if __name__ == "__main__":
    sys.exit(main())
