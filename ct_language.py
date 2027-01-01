"""Localize the Termux integration without changing Codex or its subprocesses."""
import os
import subprocess


def language():
    value = os.getenv("CODEX_TERMUX_LANG") or os.getenv("LC_ALL") or os.getenv("LC_MESSAGES")
    if not value:
        try:
            value = subprocess.check_output(
                ["/system/bin/getprop", "persist.sys.locale"],
                text=True, timeout=1, stderr=subprocess.DEVNULL
            ).strip()
        except (OSError, subprocess.SubprocessError):
            pass
    value = value or os.getenv("LANG") or "en"
    return "tr" if value.lower().replace("_", "-").split(".")[0].split("-")[0] == "tr" else "en"


LANGUAGE = language()


def msg(english, turkish):
    return turkish if LANGUAGE == "tr" else english
