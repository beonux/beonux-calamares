#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Detect host CPU microarchitecture (znver4 vs x86-64-v3) and Apple T2 hardware
# so Calamares configures optimal CachyOS/Beonux repositories and kernel flags.
set -euo pipefail

TARGET_ROOT="${1:-}"
CPUINFO_FILE="${BEONUX_CPUINFO_FILE:-/proc/cpuinfo}"
DMI_VENDOR_FILE="${BEONUX_DMI_VENDOR_FILE:-/sys/class/dmi/id/sys_vendor}"
DMI_PRODUCT_FILE="${BEONUX_DMI_PRODUCT_FILE:-/sys/class/dmi/id/product_name}"

detect_tier() {
    local flags vendor
    flags="$(grep -m1 '^flags' "$CPUINFO_FILE" 2>/dev/null || true)"
    vendor="$(grep -m1 '^vendor_id' "$CPUINFO_FILE" 2>/dev/null || true)"

    if [[ "$vendor" == *"AuthenticAMD"* ]] && [[ "$flags" == *"avx512f"* ]] && [[ "$flags" == *"avx512vl"* ]]; then
        printf 'znver4'
    else
        printf 'x86-64-v3'
    fi
}

detect_apple_t2() {
    local vendor="" product=""
    [ -r "$DMI_VENDOR_FILE" ] && vendor="$(cat "$DMI_VENDOR_FILE" 2>/dev/null || true)"
    [ -r "$DMI_PRODUCT_FILE" ] && product="$(cat "$DMI_PRODUCT_FILE" 2>/dev/null || true)"

    if [[ "$vendor" == *"Apple"* ]] && [[ "$product" =~ ^(MacBookAir[89]|MacBookPro1[56]|iMac20|iMacPro1|Macmini8|MacPro7), ]]; then
        printf 'true'
    else
        printf 'false'
    fi
}

TIER="$(detect_tier)"
APPLE_T2="$(detect_apple_t2)"

if [ "${BEONUX_DETECT_ONLY:-0}" = "1" ]; then
    printf 'tier=%s\napple_t2=%s\n' "$TIER" "$APPLE_T2"
    exit 0
fi

if [ -n "$TARGET_ROOT" ] && [ -d "$TARGET_ROOT" ]; then
    mkdir -p "${TARGET_ROOT}/etc/beonux"
    cat > "${TARGET_ROOT}/etc/beonux/hardware.conf" <<EOF
BEONUX_CPU_TIER="${TIER}"
BEONUX_APPLE_T2="${APPLE_T2}"
EOF
    if [ "$APPLE_T2" = "true" ]; then
        mkdir -p "${TARGET_ROOT}/etc/modules-load.d"
        cat > "${TARGET_ROOT}/etc/modules-load.d/beonux-apple-t2.conf" <<'EOF'
# Apple Intel T2 hardware support (e.g. MacBook Air 2018 to 2020)
t2bce_dma
t2bce_core
t2bce_vhci
hid-apple
EOF
    fi
fi

echo "[beonux-calamares-hwdetect] Selected tier=${TIER} apple_t2=${APPLE_T2}"
