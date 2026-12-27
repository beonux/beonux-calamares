"""The check of the installer's settings names each fault in a broken copy of them."""

import contextlib
import importlib.util
import io
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = "etc/calamares/settings.conf"
MODULES = "etc/calamares/modules"
BRAND = "branding/beonux"
DESKTOP = "usr/share/applications/beonux-calamares.desktop"
FAULTS = (
    (SETTINGS, "\n", "\n\t", "Tab character"),
    (SETTINGS, "---", "", "document marker"),
    (SETTINGS, "branding: beonux", "branding: other", "must set 'branding"),
    (SETTINGS, "sequence:", "order:", "No modules"),
    (SETTINGS, "      - shellprocess@", "      - shellprocess@no", "missing from instances"),
    (SETTINGS, "      - mount", "      - nowhere", "Missing module config"),
    (f"{MODULES}/mount.conf", "/@ai_models", "/@other", "mount.conf missing"),
    (f"{MODULES}/welcome.conf", "requiredStorage: 30", "requiredStorage: 3", "welcome.conf must"),
    (f"{MODULES}/services-systemd.conf", "name: sshd", "name: other", "services-systemd.conf must"),
    (f"{BRAND}/branding.desc", "productLogo", "other", "missing productLogo"),
    (f"{BRAND}/logo.svg", "</svg>", "<circle/></svg>", "without a circle"),
    (f"{BRAND}/show.qml", "{", "{{", "Unbalanced braces"),
    (DESKTOP, "[Desktop Entry]", "[Other]", "missing [Desktop Entry]"),
    (DESKTOP, "Exec=", "Run=", "missing 'Exec'"),
)


class TestCheckCalamares(unittest.TestCase):
    """Each test starts from a copy of the settings."""

    def setUp(self) -> None:
        """Copy the settings, and point the check at the copy."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.copy = Path(folder.name)
        for name in ("etc", "branding", "usr"):
            shutil.copytree(ROOT / name, self.copy / name)
        path = ROOT / "scripts/check-calamares.py"
        spec = importlib.util.spec_from_file_location("check_calamares", path)
        self.check = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.check)
        self.check.ROOT = self.copy

    def complaint(self) -> str:
        """Run the check, which must refuse the copy, and return its words."""
        words = io.StringIO()
        with (
            contextlib.redirect_stderr(words),
            contextlib.redirect_stdout(io.StringIO()),
            self.assertRaises(SystemExit) as end,
        ):
            self.check.main()
        self.assertEqual(end.exception.code, 1)
        return words.getvalue()

    def test_every_fault_is_named(self) -> None:
        """One fault at a time."""
        for name, old, new, words in FAULTS:
            path = self.copy / name
            before = path.read_text(encoding="utf-8")
            self.assertIn(old, before)
            path.write_text(before.replace(old, new, 1), encoding="utf-8")
            with self.subTest(words):
                self.assertIn(words, self.complaint())
            path.write_text(before, encoding="utf-8")

    def test_missing_files_are_named(self) -> None:
        """A picture of the brand, and the settings of a step that has a name of its own."""
        (self.copy / BRAND / "logo.svg").unlink()
        self.assertIn("missing asset", self.complaint())
        for path in (self.copy / MODULES).glob("shellprocess*.conf"):
            path.unlink()
        self.assertIn("Missing instance config", self.complaint())

    def test_yaml_is_read_when_the_computer_can(self) -> None:
        """PyYAML is not needed. Where it is there, the root must be a mapping."""
        for root, accepted in (([], False), ({}, True)):
            reader = types.SimpleNamespace(safe_load=lambda _text, root=root: root)
            with mock.patch.dict(sys.modules, {"yaml": reader}):
                if accepted:
                    self.assertTrue(self.check.check_yaml_syntax(self.copy / SETTINGS))
                else:
                    self.assertIn("must be a mapping", self.complaint())
        with mock.patch.dict(sys.modules, {"yaml": None}):
            self.assertTrue(self.check.check_yaml_syntax(self.copy / SETTINGS))


if __name__ == "__main__":
    unittest.main()
