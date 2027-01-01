#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lang=${CODEX_TERMUX_LANG:-}
for locale in "${LC_ALL:-}" "${LC_MESSAGES:-}"; do
    case "$locale" in C|C.*|POSIX|"") continue ;; esac
    lang=${lang:-$locale}
done
lang=${lang:-$(/system/bin/getprop persist.sys.locale 2>/dev/null || true)}
message() {
    case "${lang:-${LANG:-en}}" in
        tr|tr[-_.]*) echo "$2" ;;
        *) echo "$1" ;;
    esac
}
[[ ${PREFIX:-} == /data/data/com.termux/files/usr && $HOME == /data/data/com.termux/files/home ]] || { message 'The standard Termux installation path is required.' 'Standart Termux dizini gerekli.'; exit 1; }
dir="$PREFIX/libexec/codex-termux-rc"
bin="$PREFIX/bin/codex"
pkg="$HOME/.codex/packages/app-server-daemon"
real="$dir/codex"
command -v python >/dev/null || { echo "pkg install python"; exit 1; }
dpkg-query -W codex >/dev/null
[[ -x $bin && -x $PREFIX/bin/codex-code-mode-host ]]
if [[ -e $pkg/current || -L $pkg/current ]]; then
    [[ $(readlink "$pkg/current") == termux && -L $pkg/current/bin/codex ]] || { message 'Existing server package left unchanged.' 'Mevcut sunucu paketine dokunulmadı.'; exit 1; }
fi
[[ ! -L $HOME/.rcd && ! -L $dir ]] || exit 1
mkdir -p "$dir" "$HOME/.rcd"
chmod 700 "$HOME/.rcd"
install -m 600 terminal.py updater.py ct_language.py "$dir/"
pwd -P > "$dir/source"
clang -O2 -shared -fPIC -Wall -Werror -DSOCKET_ROOT=\"/tmp/codex-daemon-$(id -u)\" \
    -DLOCAL_DIR=\"$HOME/.rcd\" paths.c -ldl -o "$dir/paths.so.new"
mv "$dir/paths.so.new" "$dir/paths.so"
ln -sfn "$PREFIX/bin/codex-code-mode-host" "$dir/codex-code-mode-host"
if [[ $(dpkg-divert --truename "$bin") == "$bin" ]]; then
    [[ ! -e $real ]]
    dpkg-divert --local --add --rename --divert "$real" "$bin"
    trap 'dpkg-divert --local --remove --rename --divert "$real" "$bin"' ERR
    install -m 700 launcher "$bin"
    trap - ERR
else
    [[ $(dpkg-divert --truename "$bin") == "$real" && -x $real ]] || exit 1
    install -m 700 launcher "$bin"
fi
mkdir -p "$pkg/termux/bin"
ln -sfn "$real" "$pkg/termux/bin/codex"
ln -sfn "$PREFIX/bin/codex-code-mode-host" "$pkg/termux/bin/codex-code-mode-host"
[[ -L $pkg/current ]] || ln -s termux "$pkg/current"
"$bin" features enable daemon_auto_start
"$bin" features disable daemon_updates
"$bin" --version

git rev-parse HEAD > "$dir/revision"
