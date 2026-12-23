#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Post-install finalization inside the installed Beonux OS root.
set -euo pipefail

# Lock the root account (administrative access is via wheel + sudo)
passwd -l root >/dev/null 2>&1 || true

# Activate Beonux Dusk Plymouth splash if plymouth is installed
if command -v plymouth-set-default-theme >/dev/null 2>&1; then
    plymouth-set-default-theme beonux || true
fi

# Ensure systemd-sysext extensions directory and dedicated AI models path exist
mkdir -p /var/lib/extensions /var/lib/ai-models

# Pre-create ~/Applications for the newly created user account(s)
for home_dir in /home/*; do
    [ -d "$home_dir" ] || continue
    user="$(basename "$home_dir")"
    if id "$user" >/dev/null 2>&1; then
        install -d -o "$user" -g "$user" -m 0755 "${home_dir}/Applications"
    fi
done

echo "[beonux-calamares-finalize] Beonux OS target finalization complete."
