#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
dir="$PREFIX/libexec/codex-termux-rc"
bin="$PREFIX/bin/codex"
pkg="$HOME/.codex/packages/app-server-daemon"
real="$dir/codex"
[[ $(dpkg-divert --truename "$bin") == "$real" && -x $real ]]
grep -q '^# codex-termux-rc launcher$' "$bin"
"$bin" app-server daemon stop
"$bin" features disable daemon_auto_start
"$bin" features enable daemon_updates
mv "$bin" "$dir/launcher.backup"
trap 'mv "$dir/launcher.backup" "$bin"' ERR
dpkg-divert --local --remove --rename --divert "$real" "$bin"
trap - ERR
if [[ $(readlink "$pkg/current") == termux && $(readlink "$pkg/termux/bin/codex") == "$real" ]]; then
    unlink "$pkg/current"
    unlink "$pkg/termux/bin/codex"
    if [[ $(readlink "$pkg/termux/bin/codex-code-mode-host") == "$PREFIX/bin/codex-code-mode-host" ]]; then
        unlink "$pkg/termux/bin/codex-code-mode-host"
    fi
fi
rm -f "$dir/ct_language.py" "$dir/updater.py" "$dir/source" "$dir/revision" "$dir/terminal.py" "$dir/launcher.backup" "$dir/paths.so" "$dir/codex-code-mode-host"
"$bin" --version
