<p align="right"><b>English</b> · <a href="README.tr.md">Türkçe</a></p>

<p align="center"><img src="docs/cover.svg" width="100%" alt="Codex Termux"/></p>

<p align="center">
  <a href="https://github.com/burakaradmr/codex-termux/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/burakaradmr/codex-termux?style=flat-square&amp;labelColor=102327&amp;color=87fcbc"/></a>
  <img alt="Android ARM64" src="https://img.shields.io/badge/Android-ARM64-87fcbc?style=flat-square&amp;labelColor=102327"/>
  <img alt="Codex CLI 0.174.0" src="https://img.shields.io/badge/Codex_CLI-0.174.0-ffc676?style=flat-square&amp;labelColor=102327"/>
  <a href="#language"><img alt="English and Turkish" src="https://img.shields.io/badge/EN-TR-87fcbc?style=flat-square&amp;labelColor=102327"/></a>
</p>

<p align="center">
  <b>Run Codex CLI on your Android phone.</b><br/>
  Dictate a prompt, edit it in Termux, then copy the reply into any Android app.
</p>

<p align="center"><a href="#install">Install</a> · <a href="#first">First session</a> · <a href="#commands">Commands</a> · <a href="#api">Termux:API</a> · <a href="#updates">Updates</a> · <a href="#help">Help</a></p>

<a id="install"></a>

## Install

You need a standard Termux installation. No root required. Save your work and close any running Codex sessions first.

```sh
pkg install git clang python codex
git clone https://github.com/burakaradmr/codex-termux.git
cd codex-termux
bash install.sh
codex
```

The [installer](install.sh) changes the executable path. Keep the cloned directory for updates and removal. **Remote Control works without Termux:API.** For clipboard access and dictation, [install both API components](#api).

<a id="first"></a>

## First session

Sign in if prompted. Try this in a project you know.

1. Type `/voice` and say “Which file should I open first to understand this project?”
2. Read the draft. Change anything you like, then press Enter.
3. When the reply is complete, type `/copy`. Paste the answer into your notes.

**Want to connect a second device?** Type `/rc`, select **Enable**, then **Add device**. Keep the pairing code private. Select **Disable** to turn access off. Android may disconnect you if it stops the background process.

<a id="commands"></a>

## Commands

Type a command on an empty chat line and press Enter. The added shortcuts do not appear in Codex autocomplete. Bracketed pastes are ignored.

| Command | What it does | Requires Termux:API |
| --- | --- | --- |
| `/rc` | Opens the built-in Remote Control menu | No |
| `/copy` | Copies the last assistant reply as Markdown | Yes |
| `/export clipboard` | Copies the whole conversation, including your messages and command output | Yes |
| `/voice` | Dictates a draft using Android speech recognition. Review it before sending. | Yes |
| `/termux` | Shows a shortcut reminder at the top of the terminal | No |

Shortcuts work in interactive sessions started with `codex`, `codex resume`, `codex fork` or `codex --no-alt-screen`. Run `CODEX_TERMUX_KEYS=0 codex` to use only built-in commands.

<a id="api"></a>

## Termux:API

Skip this section if you already have both components.

1. Install the [Termux:API Android app](https://github.com/termux/termux-api) from the same source as Termux. For example, if you installed Termux from F-Droid, use [Termux:API from F-Droid](https://f-droid.org/packages/com.termux.api/).
2. Run `pkg install termux-api` in Termux to install the command-line tools.
3. Allow microphone access for dictation. Your Android speech recognition provider determines how audio is processed.

Check the app and both commands with the following lines. Expect one APK path and two command paths. If Android restricts package visibility, check Settings → Apps. These checks do not test microphone access.

```sh
/system/bin/pm path com.termux.api
command -v termux-clipboard-set termux-speech-to-text
```

<details>
<summary><b>What gets copied?</b></summary>

Copying uses Codex’s `/export` command. It writes a temporary Markdown transcript under the private `~/.rcd` directory and removes it afterward. A forced shutdown can leave a file behind. Wait until the current task finishes before copying. The parser uses Markdown section headings, so matching headings inside replies may affect the result. Check for sensitive content before sharing.

</details>

<a id="updates"></a>

## Updates

Running `codex` interactively without arguments checks for updates **once every 20 hours**. The launcher refreshes the Termux package index and checks the GitHub `main` branch. It shows the available versions before asking you to choose.

| Choice | Action |
| --- | --- |
| **Enter** or **1** | Install the listed updates and open Codex |
| **2** | Skip until the next scheduled check |
| **3** | Skip the displayed package version and Git revision independently |

Use `codex termux-update` to check immediately, including skipped versions, and return to the shell. Use `CODEX_TERMUX_UPDATE=0 codex` to bypass the next check. Scripts and subcommands such as `codex exec` skip the startup menu.

If the package index cannot be refreshed, the launcher uses the local cache. Preferences live in `~/.cache/codex-termux/state.json`. Updating the integration requires a clean checkout on `main`. The updater fast-forwards to the displayed commit and runs its `install.sh`. Save local changes first.

<details>
<summary><b>Manual updates and migration</b></summary>

Codex CLI updates arrive through the Termux package repository. Release dates may differ from desktop releases. Save your work and close open sessions before upgrading.

```sh
pkg update
apt-cache policy codex
apt install --only-upgrade codex
codex --version
```

Compare `Installed` and `Candidate` to see whether an upgrade is available. If the background server still reports an older version, save active work before running `codex app-server daemon restart`. Restarting can interrupt connected sessions.

To update the integration, run these commands in the cloned repository.

```sh
git pull --ff-only
bash install.sh
```

Migrating from `codex-termux-rc`? Install the dependencies above, then run `git remote set-url origin https://github.com/burakaradmr/codex-termux.git` in the old checkout before pulling. The internal directory retains its original name to preserve package diversion.

</details>

<a id="language"></a>

## Language

The launcher, update menu and shortcut notices use Turkish on Turkish devices and English everywhere else. To override the language for one session, run either command.

```sh
CODEX_TERMUX_LANG=en codex
CODEX_TERMUX_LANG=tr codex
```

For a persistent choice, add `export CODEX_TERMUX_LANG=en` or `export CODEX_TERMUX_LANG=tr` to your shell profile. Language detection checks `CODEX_TERMUX_LANG`, `LC_ALL`, `LC_MESSAGES`, the Android system locale and `LANG`, in that order. This setting leaves Codex’s native interface and response language unchanged.

<a id="help"></a>

## Help

<details>
<summary><b>Why is Enable unavailable?</b></summary>

If **Enable** is unavailable, exit with `/exit` and check the launcher and server.

```sh
type -a codex
codex --version
codex app-server daemon version
```

Remove stale aliases or shell functions and reopen Termux. If the server is stopped, try `codex app-server daemon start`. New Codex releases may change socket paths or export formatting. [Report an issue](https://github.com/burakaradmr/codex-termux/issues) with the version and error message. Keep credentials, transcripts and pairing codes private.

</details>

<details>
<summary><b>What works on Android?</b></summary>

The built-in `/daemon`, `/config`, `/model`, `/permissions`, `/theme`, `/usage` and `/worktree` menus opened in testing. `/ide` requires an active VS Code or Cursor extension. Desktop handoff via `/app` is unavailable on Android. Dictation is single-shot. Live voice conversations and partial reply selection are unsupported.

</details>

<details>
<summary><b>How does the launcher work?</b></summary>

- The [launcher](launcher) loads a small shared library through `LD_PRELOAD` for Codex and its child processes. It maps the private socket directory from `/tmp/codex-daemon-<UID>` to `~/.rcd` with permissions `0700`. When Codex reads the socket link, the library returns the logical path Codex expects.
- `dpkg-divert` keeps the packaged binary at `$PREFIX/libexec/codex-termux-rc/codex` and the launcher at the normal `codex` path.
- The installer creates the `~/.codex/packages/app-server-daemon/current` link, enables automatic server startup and disables independent server updates. Termux manages the CLI package.

</details>

<details>
<summary><b>How do I uninstall it?</b></summary>

Disable Remote Control and save your work. Run `bash uninstall.sh` in the cloned repository. The script stops the server, restores the packaged executable and resets `daemon_auto_start=false` and `daemon_updates=true`. Reapply any custom settings afterward. Chats, account data and `~/.rcd` are preserved.

</details>

---

Tested on Android ARM64 with Codex CLI 0.174.0. Run `python -B -m unittest -v` to test the integration. Tests simulate Android API calls.

Independent community project by [@burakaradmr](https://github.com/burakaradmr). Unaffiliated with OpenAI and Termux.
