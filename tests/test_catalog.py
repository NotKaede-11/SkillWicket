import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    def test_portable_catalog(self):
        rows = json.loads(subprocess.check_output(
            [sys.executable, "-B", str(ROOT / "install.py"), "--catalog", "--json"]))
        self.assertEqual(len(rows), 44)
        self.assertEqual(len({r["name"] for r in rows}), len(rows))
        for row in rows:
            path = ROOT / row["path"]
            self.assertFalse(Path(row["path"]).is_absolute())
            self.assertTrue(path.resolve().is_relative_to(ROOT) and path.is_file())
            self.assertIn(row["invocation"], {"manual-only", "auto-eligible"})

    def test_reference_tables(self):
        for name, count in [("motion-graphics/references/effects.md", 50),
                            ("web-design-evidence/references/directory.md", 24)]:
            body = (ROOT / "skills" / name).read_text(encoding="utf-8")
            # Count the catalog itself. Later comparison tables contain decisions, not entries.
            table = next(block for block in body.split("\n\n") if block.startswith("| "))
            names = [line.split("|")[1].strip() for line in table.splitlines() if line.startswith("| ")][1:]
            self.assertEqual(len(names), count)
            self.assertEqual(len(set(names)), count)
