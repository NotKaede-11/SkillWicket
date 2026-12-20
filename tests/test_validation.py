import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate import validate


class ValidationTests(unittest.TestCase):
    def test_private_state_and_synthetic_credential(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            (root / "install_manifest.json").write_text("{}")
            (root / "sample.json").write_text(json.dumps({"key": "ghp_" + "a" * 36}))
            errors = validate(root)[0]
            self.assertTrue(any("local state" in m for m in errors))
            self.assertTrue(any("possible credential" in m for m in errors))

    def test_docs_pin_drift(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            guide = root / "optional/tool-companions/modern-web-guidance/SKILL.md"
            guide.parent.mkdir(parents=True)
            guide.write_text("modern-web-guidance@2.0.1")
            (root / "README.md").write_text("Modern Web Guidance v2.0.0")
            self.assertTrue(any("version mismatch" in m for m in validate(root)[0]))
