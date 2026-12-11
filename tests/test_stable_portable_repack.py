import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from repack_stable_portable import _written_external_attr, repack_portable_zip


class StablePortableRepackTests(unittest.TestCase):
    def test_zero_external_attr_uses_zipfile_write_default(self):
        self.assertEqual(_written_external_attr(0), 0o600 << 16)
        self.assertEqual(_written_external_attr(32), 32)

    def test_candidate_root_is_replaced_without_payload_change(self):
        candidate = "Taxo_v10_29_candidate_r8_Windows_x64"
        stable = "Taxo_v10_29_r8_Windows_x64"
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.zip"
            output = Path(tmp) / "fixed.zip"
            with zipfile.ZipFile(source, "w") as archive:
                archive.writestr(f"{candidate}/Taxo.exe", b"same-executable-bytes")
                archive.writestr(
                    f"{candidate}/_internal/assets/file.txt",
                    b"same-assets",
                )
                archive.writestr(
                    f"__MACOSX/{candidate}/._Taxo.app",
                    b"same-appledouble",
                )

            self.assertTrue(
                repack_portable_zip(source, output, candidate, stable)
            )

            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
                self.assertIn(f"{stable}/Taxo.exe", names)
                self.assertIn(f"{stable}/_internal/assets/file.txt", names)
                self.assertIn(f"__MACOSX/{stable}/._Taxo.app", names)
                self.assertFalse(any("candidate_r8" in name for name in names))
                self.assertEqual(
                    archive.read(f"{stable}/Taxo.exe"),
                    b"same-executable-bytes",
                )
                self.assertEqual(
                    archive.read(f"{stable}/_internal/assets/file.txt"),
                    b"same-assets",
                )

    def test_already_clean_archive_is_copied_byte_for_byte(self):
        candidate = "Taxo_v10_29_candidate_r8_macOS_arm64"
        stable = "Taxo_v10_29_r8_macOS_arm64"
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.zip"
            output = Path(tmp) / "fixed.zip"
            with zipfile.ZipFile(source, "w") as archive:
                archive.writestr(
                    f"{stable}/Taxo.app/Contents/MacOS/Taxo",
                    b"binary",
                )

            self.assertFalse(
                repack_portable_zip(source, output, candidate, stable)
            )
            self.assertEqual(source.read_bytes(), output.read_bytes())


if __name__ == "__main__":
    unittest.main()
