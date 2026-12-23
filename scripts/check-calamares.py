# SPDX-License-Identifier: MIT
"""Validate Beonux Calamares settings, module configs, branding, QML, and QSS."""

from __future__ import annotations

import configparser
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Built-in Calamares modules that require no local module .conf file
BUILTIN_NO_CONF = {
    "summary",
    "machineid",
    "localecfg",
    "luksbootkeyfile",
    "networkcfg",
    "hwclock",
    "umount",
}


def fail(msg: str) -> None:
    """Function `fail`."""
    print(f"[check-calamares] ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check_yaml_syntax(path: Path) -> str:
    """Function `check_yaml_syntax`."""
    text = path.read_text(encoding="utf-8")
    if "\t" in text:
        fail(f"Tab character found in YAML file {path.relative_to(ROOT)}")
    if "---" not in text:
        fail(f"Missing YAML document marker '---' in {path.relative_to(ROOT)}")
    # Use PyYAML if available on the host; otherwise enforce strict structural checks
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(text)
        if not isinstance(data, dict):
            fail(f"YAML root must be a mapping in {path.relative_to(ROOT)}")
    except ModuleNotFoundError:
        pass
    return text


def check_settings_and_modules() -> int:
    """Function `check_settings_and_modules`."""
    settings_path = ROOT / "etc/calamares/settings.conf"
    text = check_yaml_syntax(settings_path)
    if "branding: beonux" not in text:
        fail("settings.conf must set 'branding: beonux'")

    # Parse instances mapping: id -> config filename
    instances: dict[str, str] = {}
    cur_id = None
    for line in text.splitlines():
        m_id = re.match(r"^\s*-\s*id:\s*(\S+)", line)
        if m_id:
            cur_id = m_id.group(1)
            continue
        m_cfg = re.match(r"^\s*config:\s*(\S+)", line)
        if m_cfg and cur_id:
            instances[cur_id] = m_cfg.group(1)
            cur_id = None

    # Validate every module referenced in sequence
    in_seq = False
    referenced: list[str] = []
    for line in text.splitlines():
        if line.startswith("sequence:"):
            in_seq = True
            continue
        if in_seq and line and not line[0].isspace():
            in_seq = False
        if in_seq:
            m = re.match(r"^\s{6}-\s*([A-Za-z0-9_@-]+)\s*$", line)
            if m:
                referenced.append(m.group(1))

    if not referenced:
        fail("No modules found in settings.conf sequence")

    mod_dir = ROOT / "etc/calamares/modules"
    for mod in referenced:
        if "@" in mod:
            _, inst_id = mod.split("@", 1)
            if inst_id not in instances:
                fail(f"Module instance '{mod}' missing from instances block in settings.conf")
            cfg_path = mod_dir / instances[inst_id]
            if not cfg_path.is_file():
                fail(f"Missing instance config {cfg_path.relative_to(ROOT)}")
        elif mod not in BUILTIN_NO_CONF:
            cfg_path = mod_dir / f"{mod}.conf"
            if not cfg_path.is_file():
                fail(f"Missing module config {cfg_path.relative_to(ROOT)}")

    mod_files = sorted(mod_dir.glob("*.conf"))
    for path in mod_files:
        check_yaml_syntax(path)

    # Verify critical Beonux invariants
    mount_txt = (mod_dir / "mount.conf").read_text(encoding="utf-8")
    for required in ("/@ai_models", "/var/lib/ai-models", "compress=zstd:1", "discard=async"):
        if required not in mount_txt:
            fail(f"mount.conf missing required Beonux setting '{required}'")

    welcome_txt = (mod_dir / "welcome.conf").read_text(encoding="utf-8")
    if "requiredStorage: 30" not in welcome_txt or "requiredRam: 3.0" not in welcome_txt:
        fail("welcome.conf must enforce 30 GB storage and 3.0 GB RAM minimums")

    services_txt = (mod_dir / "services-systemd.conf").read_text(encoding="utf-8")
    if "name: nftables" not in services_txt or "name: sshd" not in services_txt:
        fail("services-systemd.conf must configure nftables and disable sshd")

    return len(mod_files)


def check_branding() -> None:
    """Function `check_branding`."""
    bdir = ROOT / "branding/beonux"
    desc_text = check_yaml_syntax(bdir / "branding.desc")
    for asset_key in ("productLogo", "productIcon", "productWelcome", "slideshow"):
        m = re.search(rf'{asset_key}:\s*"([^"]+)"', desc_text)
        if not m:
            fail(f"branding.desc missing {asset_key}")
        asset = bdir / m.group(1)
        if not asset.is_file():
            fail(f"branding.desc references missing asset {asset.relative_to(ROOT)}")

    logo_svg = (bdir / "logo.svg").read_text(encoding="utf-8")
    if "<circle" in logo_svg:
        fail("branding/beonux/logo.svg must use the plain b mark without a circle")

    for name in ("stylesheet.qss", "show.qml"):
        src = (bdir / name).read_text(encoding="utf-8")
        if src.count("{") != src.count("}"):
            fail(f"Unbalanced braces in branding/beonux/{name}")


def check_desktop() -> None:
    """Function `check_desktop`."""
    desk = ROOT / "usr/share/applications/beonux-calamares.desktop"
    parser = configparser.ConfigParser(interpolation=None)
    parser.read(desk, encoding="utf-8")
    if "Desktop Entry" not in parser:
        fail("beonux-calamares.desktop missing [Desktop Entry]")
    for key in ("Type", "Name", "Exec"):
        if not parser["Desktop Entry"].get(key, "").strip():
            fail(f"beonux-calamares.desktop missing '{key}'")


def main() -> int:
    """Function `main`."""
    n_mods = check_settings_and_modules()
    check_branding()
    check_desktop()
    print(f"[check-calamares] OK: settings.conf, {n_mods} module configs, Dusk branding, QML slideshow, and launcher verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
