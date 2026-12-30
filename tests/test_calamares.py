# SPDX-License-Identifier: MIT
"""Unit tests for beonux-calamares configuration and hardware detection."""

from __future__ import annotations

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestBeonuxCalamares(unittest.TestCase):
    """Class `TestBeonuxCalamares`."""
    def test_the_installer_files_pass_their_check(self) -> None:
        """Function `test_the_installer_files_pass_their_check`."""
        res = subprocess.run(
            ["python3", str(ROOT / "scripts/check-calamares.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("[check-calamares] OK:", res.stdout)

    def test_a_macbook_air_of_2019_is_recognised(self) -> None:
        """Function `test_a_macbook_air_of_2019_is_recognised`."""
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            cpu = t / "cpuinfo"
            vendor = t / "sys_vendor"
            product = t / "product_name"
            target = t / "target"
            target.mkdir()

            cpu.write_text("vendor_id\t: GenuineIntel\nflags\t\t: avx2 bmi2 fma\n", encoding="utf-8")
            vendor.write_text("Apple Inc.\n", encoding="utf-8")
            product.write_text("MacBookAir8,2\n", encoding="utf-8")

            env = {
                **os.environ,
                "BEONUX_CPUINFO_FILE": str(cpu),
                "BEONUX_DMI_VENDOR_FILE": str(vendor),
                "BEONUX_DMI_PRODUCT_FILE": str(product),
            }
            res = subprocess.run(
                ["bash", str(ROOT / "scripts/beonux-calamares-hwdetect.sh"), str(target)],
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("tier=x86-64-v3", res.stdout)
            self.assertIn("apple_t2=true", res.stdout)
            hw_conf = (target / "etc/beonux/hardware.conf").read_text(encoding="utf-8")
            self.assertIn('BEONUX_CPU_TIER="x86-64-v3"', hw_conf)
            self.assertIn('BEONUX_APPLE_T2="true"', hw_conf)
            t2_mod = (target / "etc/modules-load.d/beonux-apple-t2.conf").read_text(encoding="utf-8")
            self.assertIn("t2bce_core", t2_mod)

    def test_every_mac_with_a_t2_chip_is_recognised(self) -> None:
        """The models of 2017 to 2020 that have the chip, and neighbours that do not."""
        with_chip = ("MacBookAir8,1", "MacBookAir8,2", "MacBookAir9,1", "MacBookPro15,1", "MacBookPro16,4", "iMac20,2",
                     "iMacPro1,1", "Macmini8,1", "MacPro7,1")
        without = ("MacBookAir7,2", "MacBookAir10,1", "MacBookPro14,3", "MacBookPro17,1", "iMac19,1", "Macmini9,1")
        with tempfile.TemporaryDirectory() as tmp:
            vendor, product = Path(tmp) / "vendor", Path(tmp) / "product"
            vendor.write_text("Apple Inc.\n", encoding="utf-8")
            env = {**os.environ, "BEONUX_DETECT_ONLY": "1", "BEONUX_CPUINFO_FILE": "/dev/null",
                   "BEONUX_DMI_VENDOR_FILE": str(vendor), "BEONUX_DMI_PRODUCT_FILE": str(product)}
            for model in with_chip + without:
                product.write_text(model + "\n", encoding="utf-8")
                found = subprocess.run(["bash", str(ROOT / "scripts/beonux-calamares-hwdetect.sh")], env=env,
                                       capture_output=True, text=True, check=True).stdout
                self.assertIn(f"apple_t2={str(model in with_chip).lower()}", found, model)

    def test_a_geekom_a9_is_recognised(self) -> None:
        """Function `test_a_geekom_a9_is_recognised`."""
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            cpu = t / "cpuinfo"
            vendor = t / "sys_vendor"
            product = t / "product_name"
            target = t / "target"
            target.mkdir()

            cpu.write_text(
                "vendor_id\t: AuthenticAMD\nflags\t\t: avx2 avx512f avx512vl avx512bw\n",
                encoding="utf-8",
            )
            vendor.write_text("GEEKOM\n", encoding="utf-8")
            product.write_text("A9 Max\n", encoding="utf-8")

            env = {
                **os.environ,
                "BEONUX_CPUINFO_FILE": str(cpu),
                "BEONUX_DMI_VENDOR_FILE": str(vendor),
                "BEONUX_DMI_PRODUCT_FILE": str(product),
            }
            res = subprocess.run(
                ["bash", str(ROOT / "scripts/beonux-calamares-hwdetect.sh"), str(target)],
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("tier=znver4", res.stdout)
            self.assertIn("apple_t2=false", res.stdout)
            self.assertFalse((target / "etc/modules-load.d/beonux-apple-t2.conf").exists())


if __name__ == "__main__":
    unittest.main()
