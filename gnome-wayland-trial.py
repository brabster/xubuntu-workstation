#!/usr/bin/python3
"""Try the proposed GNOME desktop settings in the current user session."""

import ast
import json
import os
import pwd
import subprocess
import sys
from pathlib import Path


HOME = Path.home()
STATE = HOME / ".local/state/gnome-wayland-trial"
ENV_FILE = HOME / ".config/environment.d/90-gnome-wayland-trial.conf"
ENV_CONTENT = (
    "MOZ_ENABLE_WAYLAND=1\n"
    "ELECTRON_OZONE_PLATFORM_HINT=auto\n"
    "QT_QPA_PLATFORM=wayland;xcb\n"
)
CUSTOM_ROOT = (
    "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/"
)
CUSTOM_BINDINGS = {
    name: CUSTOM_ROOT + name + "/"
    for name in ("power-off", "terminal", "files")
}
KEYS = {
    "/org/gnome/mutter/dynamic-workspaces": "false",
    "/org/gnome/desktop/wm/preferences/num-workspaces": "1",
    "/org/gnome/desktop/interface/enable-animations": "false",
    "/org/gnome/desktop/interface/color-scheme": "'prefer-dark'",
    "/org/gnome/desktop/peripherals/mouse/natural-scroll": "false",
    "/org/gnome/desktop/peripherals/touchpad/natural-scroll": "false",
    "/org/gnome/mutter/keybindings/toggle-tiled-left": "['<Alt><Shift>Left']",
    "/org/gnome/mutter/keybindings/toggle-tiled-right": "['<Alt><Shift>Right']",
    "/org/gnome/desktop/wm/keybindings/close": "['<Alt>F4']",
    "/org/gnome/shell/keybindings/toggle-application-view": "['<Alt>F3']",
    "/org/gnome/shell/keybindings/show-screenshot-ui": "['Print']",
    "/org/gnome/shell/keybindings/screenshot-window": "@as []",
    "/org/gnome/shell/extensions/window-list/grouping-mode": "'never'",
}
ENABLED = "/org/gnome/shell/enabled-extensions"
DISABLED = "/org/gnome/shell/disabled-extensions"
SHORTCUTS = "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings"
WINDOW_LIST = "window-list@gnome-shell-extensions.gcampax.github.com"
UBUNTU_EXTENSIONS = {"ubuntu-dock@ubuntu.com", "ding@rastersoft.com"}


def command(*args, capture=False):
    result = subprocess.run(args, check=True, text=True, capture_output=capture)
    return result.stdout.strip() if capture else None


def settings_list(schema, key):
    value = command("gsettings", "get", schema, key, capture=True)
    if value.startswith("@as "):
        value = value[4:]
    try:
        result = ast.literal_eval(value)
    except (SyntaxError, ValueError) as error:
        raise ValueError(f"Unexpected {schema} {key} value") from error
    if not isinstance(result, list) or not all(isinstance(item, str) for item in result):
        raise ValueError(f"Unexpected {schema} {key} value")
    return result


def variant_list(values):
    if not values:
        return "@as []"
    return json.dumps(values, ensure_ascii=False)


def resolve_terminal_launcher():
    xdg_launcher = "/usr/bin/xdg-terminal-exec"
    if os.access(xdg_launcher, os.X_OK):
        result = subprocess.run(
            (xdg_launcher, "--print-id"), check=False, text=True, capture_output=True
        )
        if result.returncode == 0 and result.stdout.strip():
            return xdg_launcher
    alternatives_launcher = "/usr/bin/x-terminal-emulator"
    if os.access(alternatives_launcher, os.X_OK):
        return alternatives_launcher
    raise ValueError("No default terminal launcher found; install or configure a terminal emulator.")


def custom_settings(terminal_launcher):
    settings = {}
    for binding, name, command_name, key in (
        ("power-off", "Power Off", "/usr/bin/gnome-session-quit --power-off", "<Alt>F5"),
        ("terminal", "Terminal", terminal_launcher, "<Alt>t"),
        ("files", "Files", "/usr/bin/nautilus --new-window", "<Alt>f"),
    ):
        settings.update({
            CUSTOM_BINDINGS[binding] + "name": repr(name),
            CUSTOM_BINDINGS[binding] + "command": repr(command_name),
            CUSTOM_BINDINGS[binding] + "binding": repr(key),
        })
    return settings


def check_session():
    if os.geteuid() == 0:
        raise ValueError("Run as the logged-in user, not with sudo.")
    if not os.environ.get("DBUS_SESSION_BUS_ADDRESS"):
        raise ValueError("Run from a terminal in the graphical user session.")


def check_wayland():
    if os.environ.get("XDG_SESSION_TYPE") != "wayland":
        raise ValueError("Log in to an Ubuntu GNOME Wayland session first.")
    if "GNOME" not in os.environ.get("XDG_CURRENT_DESKTOP", "").upper():
        raise ValueError("This trial is intended for Ubuntu GNOME.")


def undo():
    state_file = STATE / "settings.json"
    if not state_file.is_file():
        pending = STATE / "settings.pending"
        if STATE.is_dir() and set(STATE.iterdir()) <= {pending}:
            pending.unlink(missing_ok=True)
            STATE.rmdir()
            print("Incomplete backup removed; no trial settings were applied.")
            return
        raise ValueError("No saved trial settings found.")
    saved = json.loads(state_file.read_text(encoding="utf-8"))
    for key, value in saved.items():
        if value is None:
            command("dconf", "reset", key)
        else:
            command("dconf", "write", key, value)
    if ENV_FILE.is_file() and not ENV_FILE.is_symlink():
        if ENV_FILE.read_text(encoding="utf-8") == ENV_CONTENT:
            ENV_FILE.unlink()
        else:
            print(f"Kept modified environment file: {ENV_FILE}")
    state_file.unlink()
    STATE.rmdir()
    print("Settings restored. Log out and back in; installed packages remain.")


def apply():
    if STATE.exists() or STATE.is_symlink():
        raise ValueError(f"Trial state already exists at {STATE}; undo it first.")
    if ENV_FILE.exists() or ENV_FILE.is_symlink():
        raise ValueError(f"Will not overwrite existing file: {ENV_FILE}")
    if (HOME / ".config").is_symlink() or ENV_FILE.parent.is_symlink():
        raise ValueError("Refusing to modify symlinked configuration directories.")
    if not os.access("/usr/bin/gnome-session-quit", os.X_OK):
        raise ValueError("Missing /usr/bin/gnome-session-quit.")
    terminal_launcher = resolve_terminal_launcher()
    if not os.access("/usr/bin/nautilus", os.X_OK):
        raise ValueError("Missing /usr/bin/nautilus; install the Ubuntu desktop app first.")
    if command("gsettings", "get", "org.gnome.shell", "disable-user-extensions", capture=True) != "false":
        raise ValueError("GNOME user extensions are globally disabled; enable them before the trial.")
    if command("gsettings", "list-schemas", capture=True).splitlines().count(
        "org.gnome.shell.extensions.window-list"
    ) != 1:
        raise ValueError("Window List schema is unavailable after installing GNOME Shell extensions.")
    if command("dconf", "list", CUSTOM_ROOT, capture=True):
        raise ValueError("The trial shortcut path is already in use.")

    enabled = settings_list("org.gnome.shell", "enabled-extensions")
    disabled = settings_list("org.gnome.shell", "disabled-extensions")
    shortcuts = settings_list("org.gnome.settings-daemon.plugins.media-keys", "custom-keybindings")
    if any(path in shortcuts for path in CUSTOM_BINDINGS.values()):
        raise ValueError("A trial shortcut is already registered.")
    enabled = [item for item in enabled if item not in UBUNTU_EXTENSIONS and item != WINDOW_LIST]
    enabled.append(WINDOW_LIST)
    disabled = [item for item in disabled if item not in UBUNTU_EXTENSIONS and item != WINDOW_LIST]
    disabled.extend(sorted(UBUNTU_EXTENSIONS))
    values = dict(KEYS)
    unmaximize_key = "/org/gnome/desktop/wm/keybindings/unmaximize"
    unmaximize = settings_list("org.gnome.desktop.wm.keybindings", "unmaximize")
    values[unmaximize_key] = variant_list(
        [binding for binding in unmaximize if binding != "<Alt>F5"]
    )
    window_menu_key = "/org/gnome/desktop/wm/keybindings/activate-window-menu"
    window_menu = settings_list("org.gnome.desktop.wm.keybindings", "activate-window-menu")
    values[window_menu_key] = variant_list(
        [binding for binding in window_menu if binding != "<Alt>F3"]
    )
    values.update(custom_settings(terminal_launcher))
    values.update({
        ENABLED: variant_list(enabled),
        DISABLED: variant_list(disabled),
        SHORTCUTS: variant_list(shortcuts + list(CUSTOM_BINDINGS.values())),
    })

    saved = {}
    for key in values:
        value = command("dconf", "read", key, capture=True)
        saved[key] = value or None
    STATE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    STATE.mkdir(mode=0o700)
    state_file = STATE / "settings.json"
    pending = STATE / "settings.pending"
    fd = os.open(pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as output:
        json.dump(saved, output)
    pending.replace(state_file)
    print(f"Original settings saved in {state_file}", flush=True)

    ENV_FILE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(ENV_FILE, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as output:
        output.write(ENV_CONTENT)
    for key, value in values.items():
        command("dconf", "write", key, value)
    print("Trial settings applied. Log out and back in to load extensions and environment.")
    print("Alt+F5 opens the power-off confirmation; cancel it while testing.")
    print("Alt+F4 closes a window; Alt+F3 opens the applications view.")
    print("Alt+T opens Terminal; Alt+F opens Files.")
    print("Print opens the screenshot overlay; screenshots are saved and copied.")
    print("Alt+Shift+Left/Right tiles windows.")
    print("Alt+F5 overrides the usual restore/unmaximize shortcut.")
    print("The dark color preference may also make GTK apps use dark colors.")
    print(
        f"To undo: python3 {Path(__file__).resolve()} --user {os.environ.get('USER', '')} --undo"
    )


def desktop_user_session(username):
    account = pwd.getpwnam(username)
    sessions = command("loginctl", "list-sessions", "--no-legend", "--no-pager", capture=True)
    for line in sessions.splitlines():
        fields = line.split()
        if len(fields) < 3 or fields[2] != username:
            continue
        properties = command(
            "loginctl", "show-session", fields[0], "-p", "Type", "-p", "Active",
            capture=True,
        )
        if dict(item.split("=", 1) for item in properties.splitlines() if "=" in item) == {
            "Type": "wayland",
            "Active": "yes",
        }:
            break
    else:
        raise ValueError(f"No active Wayland session found for {username}.")
    runtime = Path(f"/run/user/{account.pw_uid}")
    bus = runtime / "bus"
    if not runtime.is_dir() or not bus.exists():
        raise ValueError(f"No active user D-Bus session found for {username}.")
    shell = command("pgrep", "-u", str(account.pw_uid), "-x", "gnome-shell", capture=True)
    if not shell:
        raise ValueError(f"No GNOME Shell process found for {username}.")
    return account, runtime, bus


def run_as_desktop_user(username, undo_requested):
    account, runtime, bus = desktop_user_session(username)
    if not undo_requested:
        command("apt-get", "update")
        command("apt-get", "install", "-y", "gnome-shell-extensions", "dconf-cli")
    script = str(Path(__file__).resolve())
    child = [
        "runuser", "-u", username, "--", "env",
        f"HOME={account.pw_dir}",
        f"XDG_RUNTIME_DIR={runtime}",
        f"DBUS_SESSION_BUS_ADDRESS=unix:path={bus}",
        f"USER={username}",
        "XDG_SESSION_TYPE=wayland",
        "XDG_CURRENT_DESKTOP=ubuntu:GNOME",
        sys.executable, script, "--user-session",
    ]
    if undo_requested:
        child.append("--undo")
    print(f"Applying GNOME settings for logged-in user {username}.", flush=True)
    command(*child)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--user-session":
        if os.geteuid() == 0 or args[1:] not in ([], ["--undo"]):
            raise ValueError("Invalid internal user-session invocation.")
        check_session()
        check_wayland()
        if args[1:]:
            undo()
        else:
            apply()
    else:
        if os.geteuid() != 0:
            raise ValueError("Run this script as root; it does not require sudo.")
        if len(args) not in (2, 3) or args[0] != "--user" or (len(args) == 3 and args[2] != "--undo"):
            raise ValueError("Usage: python3 gnome-wayland-trial.py --user USER [--undo]")
        run_as_desktop_user(args[1], len(args) == 3)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Trial failed: {error}", file=sys.stderr)
        if (STATE / "settings.json").is_file():
            print("Saved settings are available: rerun this script with --undo.", file=sys.stderr)
        sys.exit(1)
