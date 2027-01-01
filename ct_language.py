"""Localize the Termux integration without changing Codex or its subprocesses."""
import os


def language():
    value = os.getenv("CODEX_TERMUX_LANG", "en")
    return "tr" if value.lower().replace("_", "-").split(".")[0].split("-")[0] == "tr" else "en"


LANGUAGE = language()


def msg(english, turkish):
    return turkish if LANGUAGE == "tr" else english
