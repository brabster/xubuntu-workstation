#!/bin/bash

set -euo pipefail

echo "Checking update script works"
sudo update

echo
echo "Checking cups can be started and stopped, but not enabled"
sudo systemctl start cups
sudo systemctl stop cups
! sudo systemctl enable cups

echo "Checking UFW is active and running"
if ! systemctl is-active --quiet ufw; then
    echo "UFW service is not active!"
    exit 1
fi
if ! ufw status | grep -q "Status: active"; then
    echo "UFW firewall is not enabled!"
    exit 1
fi

echo
echo "Checking venv is required"
! pip install jsonschema # should not work because no venv

echo
echo "Checking clamav is installed"
clamscan --version

echo
echo "Checking cups is not enabled"
! systemctl is-enabled cups

echo
echo "Checking GNOME desktop defaults"
test "$(gsettings get org.gnome.mutter dynamic-workspaces)" = "false"
test "$(gsettings get org.gnome.desktop.wm.preferences num-workspaces)" = "1"
test "$(gsettings get org.gnome.desktop.interface enable-animations)" = "false"
test "$(gsettings get org.gnome.desktop.interface color-scheme)" = "'prefer-dark'"
test "$(gsettings get org.gnome.desktop.peripherals.mouse natural-scroll)" = "false"
test "$(gsettings get org.gnome.desktop.peripherals.touchpad natural-scroll)" = "false"
test "$(gsettings get org.gnome.mutter.keybindings toggle-tiled-left)" = "['<Alt><Shift>Left']"
test "$(gsettings get org.gnome.mutter.keybindings toggle-tiled-right)" = "['<Alt><Shift>Right']"
test "$(gsettings get org.gnome.shell.keybindings toggle-application-view)" = "['<Alt>F3']"
test "$(gsettings get org.gnome.shell.keybindings show-screenshot-ui)" = "['Print']"
test "$(gsettings get org.gnome.desktop.wm.keybindings close)" = "['<Alt>F4']"
! gsettings get org.gnome.desktop.wm.keybindings unmaximize | grep -F '<Alt>F5'
! gsettings get org.gnome.desktop.wm.keybindings activate-window-menu | grep -F '<Alt>F3'
case "$(gsettings get org.gnome.shell.keybindings screenshot-window)" in
    '@as []'|'[]') ;;
    *) echo "Print's direct window-capture shortcut is still enabled"; exit 1 ;;
esac
test "$(gsettings get org.gnome.shell.extensions.window-list grouping-mode)" = "'never'"
gsettings get org.gnome.shell disabled-extensions | grep -F ubuntu-dock@ubuntu.com
gsettings get org.gnome.shell disabled-extensions | grep -F ding@rastersoft.com
gnome-extensions list --enabled | grep -Fx window-list@gnome-shell-extensions.gcampax.github.com
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings | grep -F gnome-wayland-trial/power-off/
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings | grep -F gnome-wayland-trial/terminal/
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings | grep -F gnome-wayland-trial/files/
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/power-off/command | grep -Fx "'/usr/bin/gnome-session-quit --power-off'"
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/power-off/binding | grep -Fx "'<Alt>F5'"
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/terminal/binding | grep -Fx "'<Alt>t'"
terminal_command=$(dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/terminal/command)
case "${terminal_command}" in
    "'/usr/bin/xdg-terminal-exec'"|"'/usr/bin/x-terminal-emulator'") ;;
    *) echo "Terminal shortcut does not use the configured system default"; exit 1 ;;
esac
dconf read /org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/gnome-wayland-trial/files/command | grep -Fx "'/usr/bin/nautilus --new-window'"
test "${XDG_SESSION_TYPE}" = "wayland"
test "${MOZ_ENABLE_WAYLAND}" = "1"
test "${ELECTRON_OZONE_PLATFORM_HINT}" = "auto"
test "${QT_QPA_PLATFORM}" = "wayland;xcb"

echo
echo "All good."
