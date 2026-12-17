# SPDX-License-Identifier: MIT
"""Tests for the fcommerce-visual-kit CLI."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from fcommerce_visual_kit.cli import main


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_quick_flags_write_all_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "pack"
            code, stdout, _ = self.run_cli(
                [
                    "--product", "Jamdani Motif Cotton Saree",
                    "--category", "fashion",
                    "--features", "soft cotton fabric,matching blouse piece",
                    "--brand", "Rongdhonu Fashion",
                    "--out", str(out),
                ]
            )
            self.assertEqual(code, 0)
            self.assertIn("Visual pack", stdout)
            for name in ("visual_pack.json", "prompts.md", "captions.md", "poster.svg"):
                self.assertTrue((out / name).is_file(), name)
            pack = json.loads((out / "visual_pack.json").read_text(encoding="utf-8"))
            self.assertEqual(pack["product"], "Jamdani Motif Cotton Saree")
            self.assertIn("Hero product shot", (out / "prompts.md").read_text(encoding="utf-8"))
            self.assertIn("Banglish", (out / "captions.md").read_text(encoding="utf-8"))

    def test_brief_file_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = Path(tmp) / "brief.json"
            brief.write_text(
                json.dumps({"product_name": "SoundNest AirBuds Lite", "category": "electronics"}),
                encoding="utf-8",
            )
            code, _, _ = self.run_cli(["--brief", str(brief), "--out", str(Path(tmp) / "o")])
            self.assertEqual(code, 0)

    def test_invalid_json_brief_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = Path(tmp) / "brief.json"
            brief.write_text("{not json", encoding="utf-8")
            code, _, stderr = self.run_cli(["--brief", str(brief), "--out", tmp])
            self.assertEqual(code, 2)
            self.assertIn("not valid JSON", stderr)

    def test_missing_brief_file_errors(self):
        code, _, stderr = self.run_cli(["--brief", "/nonexistent/brief.json"])
        self.assertEqual(code, 2)
        self.assertIn("cannot read brief file", stderr)

    def test_no_product_errors(self):
        code, _, stderr = self.run_cli([])
        self.assertEqual(code, 2)
        self.assertIn("no product given", stderr)

    def test_invalid_category_in_brief_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = Path(tmp) / "brief.json"
            brief.write_text(
                json.dumps({"product_name": "Car", "category": "vehicles"}),
                encoding="utf-8",
            )
            code, _, stderr = self.run_cli(["--brief", str(brief), "--out", tmp])
            self.assertEqual(code, 2)
            self.assertIn("category", stderr)


if __name__ == "__main__":
    unittest.main()
