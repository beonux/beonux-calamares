<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-calamares</h1>

<p align="center">
  A heavily optimized Beonux customization of the Calamares graphical installer with automatic CPU-tier detection, Apple T2 support, Btrfs AI subvolumes, and Dusk branding.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-calamares/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-calamares/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-calamares/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-4349C8?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-calamares"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-calamares?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge" alt="License: MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/Calamares-4349C8.svg?style=for-the-badge&amp;logo=linux" alt="Calamares" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="Beonux OS desktop preview installed by beonux-calamares." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux-calamares ecosystem**

- [The beonux-calamares ecosystem](#the-beonux-calamares-ecosystem)

**Installer reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux-calamares](#when-not-to-use-beonux-calamares)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

**No image of Beonux 0.0.1 uses this.** The image of [beonux-core](https://github.com/beonux/beonux-core) brings its own installer: see [Start from a USB key](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md). This repository keeps the settings of the earlier graphical installer. To stage or package it locally:

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-calamares.git
cd beonux-calamares
make test
```

---

## Requirements

Target machine minimums enforced by [welcome.conf](etc/calamares/modules/welcome.conf): **3 GB RAM** (8 GB recommended), **30 GB storage** (50 GB SSD/NVMe recommended), and an active internet connection for online package installation. Runtime on the Live ISO requires `calamares`, `bash`, and `polkit`.

---

## Quick Start

```sh
make test
stage=$(mktemp -d)
make install DESTDIR="$stage"
ls "$stage/etc/calamares/modules"
```

---

## The beonux-calamares ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. beonux-core replaces it. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. beonux-core replaces it. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Single-Desktop Focus | Streamlined Niri + Beonux Shell flow without multi-DE clutter | Included |
| CPU & Apple T2 Detection | Auto-selects `znver4` vs `x86-64-v3` and Apple T2 `t2bce` modules | Tested |
| Btrfs & AI Subvolumes | `@`, `@home`, `@var`, `@ai_models` (`nodatacow`), `zstd:1`, LUKS2 | Included |
| Dusk Branding | Canonical plain `b` mark, Dusk QSS stylesheet, 4-slide QML tour | Included |

---

## Ecosystem comparison

| Installer | Desktop choices | Storage layout | Hardware detection |
| :--- | :---: | :---: | :---: |
| `beonux-calamares` | Beonux Desktop (Niri + Beonux Shell) | Btrfs `zstd:1` + `@ai_models` + 2 GiB ESP | `x86-64-v3` / `znver4` + Apple T2 |
| `beonux-install` (CLI) | Pre-built EROFS + dm-verity disk images | Atomic A/B image writer | `x86-64-v3` / `znver4` + Apple T2 |

See [the comparison](docs/COMPARISON.md) for guidance.

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Hardware detection check | < 20 ms | `beonux-calamares-hwdetect.sh` unit test |

See [verification notes](docs/BENCHMARKS.md).

---

## Features

### Built for one desktop, tuned for your CPU

Modeled on `CachyOS/cachyos-calamares` but focused solely on Beonux Desktop (Niri + Beonux Shell), the installer skips redundant desktop-environment selection screens and immediately configures the right microarchitecture (`znver4` on AMD Zen 4/5 or `x86-64-v3` on universal & Apple Intel T2 hardware).

### Btrfs snapshots without touching multi-GB AI models

[mount.conf](etc/calamares/modules/mount.conf) provisions `@`, `@home`, `@var`, `@log`, `@cache` with `noatime,compress=zstd:1,space_cache=v2,discard=async`, plus a dedicated `@ai_models` subvolume at `/var/lib/ai-models` (`nodatacow,noatime`) so local `llama.cpp` GGUF weights stay fast and isolated from OS snapshots.

### Zero listening ports from first boot

[services-systemd.conf](etc/calamares/modules/services-systemd.conf) enables `nftables`, `ntpd-rs`, `greetd`, `iwd`, `beonux-health`, and `systemd-sysext` while keeping `sshd` disabled and locking the `root` account in [beonux-calamares-finalize.sh](scripts/beonux-calamares-finalize.sh).

---

## Configuration

Inspect [settings.conf](etc/calamares/settings.conf) for the full module pipeline, [pacstrap.conf](etc/calamares/modules/pacstrap.conf) for the installed package set, and [branding.desc](branding/beonux/branding.desc) for Dusk visual tokens.

---

## Examples

Run hardware detection locally without touching any disk:

```sh
BEONUX_DETECT_ONLY=1 ./scripts/beonux-calamares-hwdetect.sh
```

---

## When not to use beonux-calamares

If you want to flash a pre-built immutable EROFS + `dm-verity` image directly from a headless terminal, use `beonux-install` from [beonux-iso](https://github.com/beonux/beonux-iso).

---

## Development

```sh
make test
```

`make test` validates YAML configs, verifies every module referenced in `settings.conf`, checks QML/QSS balance, runs [tests/test_calamares.py](tests/test_calamares.py) (mocking Apple MacBook Air 2019 T2 and AMD Zen 4 hardware), and verifies a staged `DESTDIR` installation.

---

## Security

Calamares runs with `pkexec` privileges during live installation only. Report security vulnerabilities privately via [SECURITY.md](SECURITY.md).

---

## Documentation

- [Master sequence](etc/calamares/settings.conf)
- [Btrfs & AI subvolumes](etc/calamares/modules/mount.conf)
- [Hardware detector](scripts/beonux-calamares-hwdetect.sh)
- [Beonux Wiki](https://wiki.beonux.com)

---

## Stability guarantees

Configuration schemas target Calamares 3.3+ on Arch/CachyOS live media.

---

## License

MIT — see [LICENSE](LICENSE). Inspired by [CachyOS-Calamares](https://github.com/CachyOS/cachyos-calamares).
