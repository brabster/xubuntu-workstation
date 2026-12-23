import ast
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("gnome_trial", ROOT / "gnome-wayland-trial.py")
trial = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(trial)


class GnomeTrialTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        home = Path(self.tmp.name)
        for name, value in {
            "HOME": home,
            "STATE": home / ".local/state/gnome-wayland-trial",
            "ENV_FILE": home / ".config/environment.d/90-gnome-wayland-trial.conf",
        }.items():
            patcher = patch.object(trial, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.values = {
            trial.ENABLED: "['keep@example.com', 'ubuntu-dock@ubuntu.com']",
            trial.DISABLED: "['other@example.com']",
            trial.SHORTCUTS: "['/existing/']",
            "/org/gnome/desktop/wm/keybindings/unmaximize": "['<Alt>F5', '<Super>Down']",
            "/org/gnome/desktop/wm/keybindings/activate-window-menu":
                "['<Alt>F3', '<Super>F3']",
            "/org/gnome/desktop/interface/enable-animations": "true",
        }
        self.calls = []
        self.fail_key = None
        self.addCleanup(patch.stopall)
        patch.object(trial, "command", side_effect=self.command).start()
        patch.object(
            trial.os,
            "access",
            side_effect=lambda path, mode: path in {
                "/usr/bin/gnome-session-quit",
                "/usr/bin/x-terminal-emulator",
                "/usr/bin/nautilus",
            },
        ).start()

    def command(self, *args, capture=False):
        self.calls.append(args)
        if args[:2] == ("gsettings", "get"):
            key = args[-1]
            if key == "disable-user-extensions":
                return "false"
            return {
                "enabled-extensions": self.values[trial.ENABLED],
                "disabled-extensions": self.values[trial.DISABLED],
                "custom-keybindings": self.values[trial.SHORTCUTS],
                "unmaximize": self.values["/org/gnome/desktop/wm/keybindings/unmaximize"],
                "activate-window-menu":
                    self.values["/org/gnome/desktop/wm/keybindings/activate-window-menu"],
            }[key]
        if args[:2] == ("gsettings", "list-schemas"):
            return "org.gnome.shell.extensions.window-list\n"
        if args[:2] == ("dconf", "list"):
            return ""
        if args[:2] == ("dconf", "read"):
            return self.values.get(args[2], "")
        if args[:2] == ("dconf", "write"):
            if args[2] == self.fail_key:
                raise subprocess.CalledProcessError(1, args)
            self.values[args[2]] = args[3]
        if args[:2] == ("dconf", "reset"):
            self.values.pop(args[2], None)
        return None

    def test_apply_and_undo_preserve_existing_settings(self):
        original = dict(self.values)
        self.assertEqual("@as []", trial.variant_list([]))
        trial.apply()
        self.assertEqual("false", self.values["/org/gnome/mutter/dynamic-workspaces"])
        self.assertEqual("1", self.values["/org/gnome/desktop/wm/preferences/num-workspaces"])
        self.assertEqual("false", self.values["/org/gnome/desktop/peripherals/mouse/natural-scroll"])
        self.assertEqual("false", self.values["/org/gnome/desktop/peripherals/touchpad/natural-scroll"])
        self.assertEqual("'prefer-dark'", self.values["/org/gnome/desktop/interface/color-scheme"])
        self.assertEqual(
            ["<Super>Down"],
            ast.literal_eval(self.values["/org/gnome/desktop/wm/keybindings/unmaximize"]),
        )
        self.assertEqual(
            ["<Super>F3"],
            ast.literal_eval(
                self.values["/org/gnome/desktop/wm/keybindings/activate-window-menu"]
            ),
        )
        self.assertEqual(
            "['<Alt><Shift>Left']",
            self.values["/org/gnome/mutter/keybindings/toggle-tiled-left"],
        )
        self.assertEqual(
            "['<Alt><Shift>Right']",
            self.values["/org/gnome/mutter/keybindings/toggle-tiled-right"],
        )
        self.assertEqual(
            "['<Alt>F3']", self.values["/org/gnome/shell/keybindings/toggle-application-view"]
        )
        self.assertEqual(
            "['Print']", trial.KEYS["/org/gnome/shell/keybindings/show-screenshot-ui"]
        )
        self.assertEqual(
            "['Print']", self.values["/org/gnome/shell/keybindings/show-screenshot-ui"]
        )
        self.assertEqual(
            "@as []", self.values["/org/gnome/shell/keybindings/screenshot-window"]
        )
        self.assertEqual("['<Alt>F4']", self.values["/org/gnome/desktop/wm/keybindings/close"])
        self.assertEqual(
            ["keep@example.com", trial.WINDOW_LIST], json.loads(self.values[trial.ENABLED])
        )
        self.assertEqual(
            ["other@example.com", *sorted(trial.UBUNTU_EXTENSIONS)],
            json.loads(self.values[trial.DISABLED]),
        )
        self.assertEqual(
            ["/existing/", *trial.CUSTOM_BINDINGS.values()],
            json.loads(self.values[trial.SHORTCUTS]),
        )
        self.assertEqual(
            "'/usr/bin/gnome-session-quit --power-off'",
            self.values[trial.CUSTOM_BINDINGS["power-off"] + "command"],
        )
        self.assertEqual(
            "'<Alt>F5'", self.values[trial.CUSTOM_BINDINGS["power-off"] + "binding"]
        )
        self.assertEqual(
            "'<Alt>t'", self.values[trial.CUSTOM_BINDINGS["terminal"] + "binding"]
        )
        self.assertEqual(
            "'/usr/bin/x-terminal-emulator'",
            self.values[trial.CUSTOM_BINDINGS["terminal"] + "command"],
        )
        self.assertEqual(
            "'<Alt>f'", self.values[trial.CUSTOM_BINDINGS["files"] + "binding"]
        )
        self.assertEqual(
            "'/usr/bin/nautilus --new-window'",
            self.values[trial.CUSTOM_BINDINGS["files"] + "command"],
        )
        self.assertEqual(trial.ENV_CONTENT, trial.ENV_FILE.read_text())
        self.assertEqual(0o600, trial.ENV_FILE.stat().st_mode & 0o777)
        self.assertEqual(0o600, (trial.STATE / "settings.json").stat().st_mode & 0o777)
        trial.undo()
        self.assertEqual(original, self.values)
        self.assertFalse(trial.ENV_FILE.exists())
        self.assertFalse(trial.STATE.exists())

    def test_terminal_launcher_prefers_supported_xdg_default(self):
        xdg_launcher = "/usr/bin/xdg-terminal-exec"
        with patch.object(trial.os, "access", return_value=True):
            with patch.object(
                trial.subprocess,
                "run",
                return_value=SimpleNamespace(
                    returncode=0, stdout="org.gnome.Ptyxis.desktop\n"
                ),
            ) as run:
                self.assertEqual(xdg_launcher, trial.resolve_terminal_launcher())
        run.assert_called_once_with(
            (xdg_launcher, "--print-id"), check=False, text=True, capture_output=True
        )

    def test_terminal_launcher_falls_back_to_system_alternative(self):
        xdg_launcher = "/usr/bin/xdg-terminal-exec"
        alternative = "/usr/bin/x-terminal-emulator"
        with patch.object(trial.os, "access", return_value=True):
            with patch.object(
                trial.subprocess, "run", return_value=SimpleNamespace(returncode=2, stdout="")
            ):
                self.assertEqual(alternative, trial.resolve_terminal_launcher())

    def test_terminal_launcher_fails_when_no_system_default_exists(self):
        with patch.object(trial.os, "access", return_value=False):
            with self.assertRaisesRegex(ValueError, "No default terminal launcher found"):
                trial.resolve_terminal_launcher()

    def test_failed_apply_can_be_undone(self):
        original = dict(self.values)
        self.fail_key = "/org/gnome/desktop/interface/enable-animations"
        with self.assertRaises(subprocess.CalledProcessError):
            trial.apply()
        self.fail_key = None
        trial.undo()
        self.assertEqual(original, self.values)

    def test_existing_environment_file_is_not_overwritten(self):
        trial.ENV_FILE.parent.mkdir(parents=True)
        trial.ENV_FILE.write_text("existing")
        with self.assertRaisesRegex(ValueError, "overwrite"):
            trial.apply()
        self.assertEqual("existing", trial.ENV_FILE.read_text())
        self.assertEqual([], self.calls)

    def test_undo_keeps_modified_environment_file(self):
        trial.apply()
        trial.ENV_FILE.write_text("user change")
        trial.undo()
        self.assertEqual("user change", trial.ENV_FILE.read_text())

    def test_existing_config_permissions_are_unchanged(self):
        config = trial.HOME / ".config"
        config.mkdir()
        config.chmod(0o755)
        trial.apply()
        self.assertEqual(0o755, config.stat().st_mode & 0o777)
        trial.undo()
        self.assertEqual(0o755, config.stat().st_mode & 0o777)

    def test_wrong_session_rejected(self):
        with patch.dict(trial.os.environ, {"XDG_SESSION_TYPE": "x11"}, clear=True):
            with self.assertRaisesRegex(ValueError, "Wayland"):
                trial.check_wayland()

    def test_incomplete_backup_can_be_cleaned_up(self):
        trial.STATE.mkdir(parents=True)
        (trial.STATE / "settings.pending").write_text("incomplete")
        trial.undo()
        self.assertFalse(trial.STATE.exists())

    def test_symlinked_config_is_rejected(self):
        (trial.HOME / ".config").symlink_to(trial.HOME, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlinked"):
            trial.apply()
        self.assertEqual([], self.calls)

    def test_root_invocation_installs_without_sudo_and_runs_as_user(self):
        account = SimpleNamespace(pw_dir="/home/tester", pw_uid=1000)
        runtime = Path("/run/user/1000")
        bus = runtime / "bus"
        with patch.object(
            trial, "desktop_user_session", return_value=(account, runtime, bus)
        ):
            trial.run_as_desktop_user("tester", False)
        self.assertEqual(("apt-get", "update"), self.calls[0])
        self.assertEqual(
            ("apt-get", "install", "-y", "gnome-shell-extensions", "dconf-cli"),
            self.calls[1],
        )
        self.assertTrue(all(call[0] != "sudo" for call in self.calls))
        self.assertIn("runuser", self.calls[2])
        self.assertIn("DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus", self.calls[2])

    def test_root_undo_does_not_install_packages_again(self):
        account = SimpleNamespace(pw_dir="/home/tester", pw_uid=1000)
        runtime = Path("/run/user/1000")
        bus = runtime / "bus"
        with patch.object(
            trial, "desktop_user_session", return_value=(account, runtime, bus)
        ):
            trial.run_as_desktop_user("tester", True)
        self.assertEqual(1, len(self.calls))
        self.assertIn("--undo", self.calls[0])


if __name__ == "__main__":
    unittest.main()
