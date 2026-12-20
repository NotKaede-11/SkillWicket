import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from scripts.validate import validate

POLICY = Path(__file__).resolve().parents[1] / "skills/task-skill-router/scripts/policy.py"


class Controls(unittest.TestCase):
    def test_frontend_privacy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ext in ("mjs", "JS", "cjs", "tsx", "jsx", "ts", "html", "css"):
                (root / ("app." + ext)).write_text("ghp_" + "a"*36)
            (root / ".env.production").write_text("example")
            issues = validate(root)[0]
            self.assertEqual(8, sum("possible credential" in i for i in issues))
            self.assertTrue(any(".env.production" in i for i in issues))

    def policy(self, *args, data=""):
        result = subprocess.run([sys.executable, "-B", str(POLICY), *args],
                                input=data, text=True, capture_output=True)
        return result.returncode, json.loads(result.stdout)

    def test_profile_preserves_selected_servers(self):
        source = {"mcpServers": {"math": {"command": "demo"}, "other": {"env": {"TOKEN": "hidden"}}}}
        code, selected = self.policy("select", "math", data=json.dumps(source))
        self.assertEqual(code, 0)
        self.assertEqual(selected, {"mcpServers": {"math": {"command": "demo"}}})
        for bad in ("{}", "invalid", '{"mcpServers":{"math":{},"math":{}}}', '{"mcpServers":{"math":null}}'):
            self.assertNotEqual(self.policy("select", "math", data=bad)[0], 0)

    def test_guard_defaults_to_deny(self):
        with tempfile.TemporaryDirectory() as tmp:
            for tool, path, allowed in [("read", "sample.txt", True), ("write", "result.txt", False),
                                        ("read", "../outside", False), ("read", ".env.local", False),
                                        ("shell", "sample.txt", False), ("write", ".git/config", False)]:
                row = json.dumps({"action": tool, "path": path})
                self.assertEqual(self.policy("guard", tmp, data=row)[0]==0, allowed)
            for path in (".git/config", ".env", ".codex/config.toml", "../other", "a:b", "."):
                row = json.dumps({"action":"write","path":path})
                self.assertNotEqual(self.policy("guard",tmp,"--allow-write",data=row)[0],0)
            event = '{"action":"write","path":"output.txt"}'
            self.assertEqual(self.policy("guard",tmp,"--allow-write",data=event)[0],0)
            self.assertFalse((Path(tmp)/"output.txt").exists())

    def test_command_exact_match_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            policy = Path(tmp) / "allowed.json"
            policy.write_text('[["git","status","--short"],["python","-B","verify.py"]]')
            def check(argv):
                return self.policy("command", str(policy), data=json.dumps({"argv": argv}))
            self.assertEqual(check(["git", "status", "--short"]), (0, {"decision": "allow"}))
            for bad in ("git status --short", [], ["git", "status"], ["git", "push"],
                        ["git", "status", "--short", "extra"], ["git", "status", "--short\n"]):
                self.assertEqual(check(bad), (1, {"decision": "deny"}))
            policy.write_text('[["git","status","--short"],null]')
            self.assertEqual(check(["git", "status", "--short"])[0], 1)

    def test_protected_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            def check(path, action="write"):
                return self.policy("guard", tmp, "--allow-write", "--protect", "src/owned",
                                   data=json.dumps(dict(path=path, action=action)))[0]
            self.assertEqual(check("src/owned/file", "read"), 0)
            self.assertEqual(check("src/owned-other/file"), 0)
            self.assertEqual(check("src/owned"), 1)
            self.assertEqual(check("src/OWNED/file"), 1)
            self.assertEqual(check("src/owned/../file"), 1)
