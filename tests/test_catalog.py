import json
import re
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

    def test_component_directory(self):
        path = ROOT / "skills/web-design-evidence/references/directory.md"
        section = path.read_text(encoding="utf-8").split("## Interface components and motion", 1)[1]
        table = next(part for part in section.split("\n\n") if part.startswith("| "))
        rows = [line.strip("|").split("|") for line in table.splitlines()[2:]]
        expected = {"motionsites.ai", "horizonx.so", "libraries.dev", "bencho.dev",
                    "www.boardui.com", "beui.dev", "transitions.dev", "uiarc.dev",
                    "kobra.systems", "evilcharts.com"}
        seen = set()
        for row in rows:
            self.assertEqual(len(row), 3)
            link = re.fullmatch(r"\[.+?\]\(https://([^/]+)/[^)]*\)", row[0].strip())
            self.assertIsNotNone(link, row[0])
            self.assertTrue(row[1].strip() and row[2].strip())
            self.assertNotIn(link[1], seen)
            seen.add(link[1])
        self.assertTrue(expected <= seen, expected - seen)
