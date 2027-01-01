"""Interactive, opt-in updates for the Termux launcher."""
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import time

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/burakaradmr/codex-termux.git"
INTERVAL = 20 * 3600
STATE = Path.home() / ".cache/codex-termux"
ENV = dict(os.environ, LC_ALL="C", GIT_TERMINAL_PROMPT="0")


def query(*args, cwd=None, seconds=5):
    return sp.check_output(["timeout", "-k", "2", str(seconds), *args],
                           cwd=cwd, env=ENV, stdin=sp.DEVNULL,
                           stderr=sp.DEVNULL, text=True).strip()


def package():
    old = query("dpkg-query", "-W", "-f=${Version}", "codex")
    new = re.search(r"Candidate:\s+(\S+)", query("apt-cache", "policy", "codex"))
    if not new or new[1] == "(none)":
        raise ValueError("Paket bulunamadı")
    if sp.call(["dpkg", "--compare-versions", new[1], "gt", old]) == 0:
        return old, new[1]


def repo():
    path = Path((ROOT / "source").read_text().strip())
    if not path.is_absolute() or not (path / ".git").exists():
        raise ValueError("Depo bulunamadı")
    return path


def tools():
    old = (ROOT / "revision").read_text().strip()
    new = query("git", "ls-remote", "--exit-code", URL, "refs/heads/main",
                cwd=repo(), seconds=8).split("\t")[0]
    if not all(re.fullmatch("[a-f0-9]{40}", x) for x in (old, new)):
        raise ValueError("Geçersiz Git sürümü")
    if old != new:
        return old, new


def install_tools(target):
    path = repo()
    def git(*args):
        return query("git", *args, cwd=path, seconds=60)
    if git("branch", "--show-current") != "main" or git("status", "--porcelain"):
        raise ValueError("main dalı ve temiz çalışma dizini gerekli")
    git("fetch", "--no-tags", URL, "refs/heads/main")
    if git("rev-parse", "FETCH_HEAD") != target:
        raise ValueError("GitHub sürümü değişti. Tekrar kontrol edin.")
    git("merge", "--ff-only", target)
    if git("rev-parse", "HEAD") != target:
        raise ValueError("Yerel sürüm farklı")
    sp.run(["bash", "install.sh"], cwd=path, check=True)


def pending(found, skipped, force):
    return {k: v for k, v in found.items()
            if v and (force or skipped.get(k) != v[1])}


def save(state):
    tmp = STATE / "state.tmp"
    tmp.write_text(json.dumps(state))
    tmp.replace(STATE / "state.json")


def main(force):
    STATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = (STATE / "lock").open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        if force:
            print("Başka bir güncelleme kontrolü sürüyor.")
        return 0
    try:
        state = json.loads((STATE / "state.json").read_text())
        if not isinstance(state, dict) or not isinstance(state.get("skip", {}), dict):
            state = {}
    except (OSError, ValueError):
        state = {}
    now = int(time.time())
    if not force and 0 <= now - int(state.get("checked", 0)) < INTERVAL:
        return 0
    print("Codex Termux · Güncellemeler kontrol ediliyor…", flush=True)
    failed = False
    try:
        query("apt-get", "-o", "Acquire::Retries=0", "-o",
              "APT::Update::Error-Mode=any", "update", seconds=12)
    except (OSError, sp.SubprocessError):
        print("Paket listesi yenilenemedi. Yerel liste kullanılıyor.")
        failed = True
    found = {}
    for name, check in (("Codex CLI", package), ("Codex Termux", tools)):
        try:
            found[name] = check()
        except (OSError, ValueError, sp.SubprocessError):
            print(name, "kontrol edilemedi.")
            failed = True
    changes = pending(found, state.setdefault("skip", {}), force)
    if not changes:
        if force and not failed:
            print("Codex CLI ve Codex Termux güncel.")
        state["checked"] = now
        save(state)
        return 0
    print("\nGüncelleme mevcut")
    for name, (old, new) in changes.items():
        if name == "Codex Termux":
            old, new = old[:8], new[:8]
        print(f"  {name}   {old} → {new}")
    print("\n1. Şimdi güncelle (Enter)\n2. Şimdilik atla\n3. Sonraki sürüme kadar atla")
    choice = input("Seçim [1/2/3] ").strip()
    if choice == "3":
        state["skip"].update({k: v[1] for k, v in changes.items()})
    elif choice in ("", "1"):
        if "Codex CLI" in changes:
            target = changes["Codex CLI"][1]
            sp.run(["apt-get", "install", "--only-upgrade", "--no-remove", "-y",
                    "codex=" + target], check=True)
        if "Codex Termux" in changes:
            install_tools(changes["Codex Termux"][1])
        print("Güncelleme tamamlandı.")
        state["checked"] = now
        save(state)
        return 10
    state["checked"] = now
    save(state)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main("--force" in sys.argv))
    except (EOFError, KeyboardInterrupt):
        sys.exit(130)
    except (OSError, ValueError, sp.SubprocessError) as exc:
        print("Güncelleme tamamlanamadı.", exc, file=sys.stderr)
        sys.exit(1)
