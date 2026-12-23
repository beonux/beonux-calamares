# beonux-calamares · comparison

| Installer | Desktop choices | Storage layout | Hardware detection |
| :--- | :---: | :---: | :---: |
| `beonux-calamares` | Beonux Desktop (Niri + Beonux Shell) | Btrfs `zstd:1` + `@ai_models` + 2 GiB ESP | `x86-64-v3` / `znver4` + Apple T2 |
| `beonux-install` (CLI) | Pre-built EROFS + dm-verity disk images | Atomic A/B image writer | `x86-64-v3` / `znver4` + Apple T2 |

See [etc/calamares/settings.conf](../etc/calamares/settings.conf) and [etc/calamares/modules/mount.conf](../etc/calamares/modules/mount.conf) for the complete module chain.
