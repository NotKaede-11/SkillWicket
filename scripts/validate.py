"""Validate this collection's deliberately simple metadata and local links.

This is not a general YAML parser or a behavioral/security certification.
Run from any directory: python -B <repo>/scripts/validate.py
"""

from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit


def iter_skill_folders(root):
    roots = [root / "skills"]
    optional_root = root / "optional"
    if optional_root.is_dir():
        roots.extend(sorted(p for p in optional_root.iterdir() if p.is_dir()))
    folders = []
    for base in roots:
        if base.is_dir():
            folders.extend(sorted(p for p in base.iterdir() if p.is_dir()))
    return folders


def validate(root):
    errors = []
    folders = iter_skill_folders(root)
    names = set()
    link_count = 0
    core_count = 0
    core_desc_chars = 0
    max_desc_chars = 0
    for folder in folders:
        if not folder.is_dir():
            continue
        entry = folder / "SKILL.md"
        if not entry.is_file():
            errors.append(f"{folder.name}: missing SKILL.md")
            continue
        text = entry.read_text(encoding="utf-8-sig")
        if len(text.encode("utf-8")) > 10240:
            errors.append(f"{folder.name}: entry over 10 KiB, move details to references")
        block = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
        fields = {}
        if block is None:
            errors.append(f"{folder.name}: missing frontmatter")
        else:
            for line in block[1].splitlines():
                item = re.fullmatch(r"([a-z-]+): ([^\n]+)", line)
                if not item or item[1] in fields:
                    errors.append(f"{folder.name}: unsupported/duplicate metadata line")
                    continue
                fields[item[1]] = item[2]
            name = fields.get("name", "")
            description = fields.get("description", "")
            if name != folder.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
                errors.append(f"{folder.name}: invalid name")
            if name in names:
                errors.append(f"{folder.name}: duplicate name")
            names.add(name)
            if not description or len(description) > 200 or any(c in description for c in "<>\n"):
                errors.append(f"{folder.name}: invalid or over-budget (>200c) description ({len(description)}c)")
            if folder.parent.name == "skills":
                core_count += 1
                core_desc_chars += len(description)
            max_desc_chars = max(max_desc_chars, len(description))
            if set(fields) - {"name", "description", "license"}:
                errors.append(f"{folder.name}: metadata outside this validator's supported subset")
            # This collection uses plain, single-line YAML scalars only.
            if any(": " in value or " #" in value or value[0] in "[{'\"&*!>|%@`" for value in fields.values()):
                errors.append(f"{folder.name}: scalar needs full YAML validation")
        ui = folder / "agents" / "openai.yaml"
        if not ui.is_file():
            errors.append(f"{folder.name}: missing UI metadata")
        else:
            strings = {}
            for line in ui.read_text(encoding="utf-8").splitlines():
                match = re.fullmatch(r"  ([a-z_]+): (\".*\")", line)
                if match:
                    try:
                        strings[match[1]] = json.loads(match[2])
                    except ValueError:
                        errors.append(f"{folder.name}: malformed quoted UI value")
            if not strings.get("display_name") or not 25 <= len(strings.get("short_description", "")) <= 64:
                errors.append(f"{folder.name}: invalid UI labels")
            prompt = strings.get("default_prompt")
            if prompt is not None and f"${folder.name}" not in prompt:
                errors.append(f"{folder.name}: default prompt lacks skill name")
            ui_text = ui.read_text(encoding="utf-8")
            policy_matches = re.findall(r"(?m)^  allow_implicit_invocation:\s*(\S+)\s*$", ui_text)
            if len(policy_matches) > 1 or any(val not in {"true", "false"} for val in policy_matches):
                errors.append(f"{folder.name}: invalid or duplicate allow_implicit_invocation policy")
        for md_file in [entry, *(folder.glob("references/*.md"))]:
            if not md_file.is_file():
                continue
            md_text = md_file.read_text(encoding="utf-8-sig")
            for script_ref in set(re.findall(r"`(?:<[^`>]+>/)?(scripts/[A-Za-z0-9._/-]+\.(?:py|sh|mjs|js|ps1))`", md_text)):
                if not (folder / script_ref).is_file():
                    errors.append(f"{folder.name}: missing inline script reference {script_ref} in {md_file.name}")
    files = []
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if {".git", ".local", "__pycache__"}.intersection(rel.parts):
            continue
        if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
            errors.append(f"{rel}: linked content requires review")
            continue
        if (path.name.lower().startswith(".env.") and path.name != ".env.example") or path.name.lower() in {".skillspindle-backups", ".skillspindle-upstream", "install_manifest.json",
                         ".env", "credentials.json", "id_rsa", "id_ed25519"} or path.suffix.lower() in {".key", ".p12", ".pfx", ".pem"}:
            errors.append(f"{rel}: local state or sensitive filename")
        if path.is_file():
            files.append(path)
    for path in files:
        if path.suffix.lower() not in {".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts", ".html", ".css", ".vue", ".svelte", ".toml", ".ini", ".cfg", ".md", ".yaml", ".yml", ".sh", ".py", ".json", ".ps1", ".txt"} and path.name != ".env.example" or path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8-sig")
        label = path.relative_to(root)
        if re.search(r"[A-Za-z]:[\\/]Users[\\/]|file:///(?:[A-Za-z]:|Users/|home/)|/(?:Users|home)/[\w.-]+/|https?://[^\s/]+\.onrender\.com", text, re.I):
            errors.append(f"{label}: private workstation/app reference")
        if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{30,}|\bsk-[A-Za-z0-9]{32,}", text):
            errors.append(f"{label}: possible credential")
        if re.search(r"\[TODO:|\[INSERT[ _]|\bFIXME\b", text):
            errors.append(f"{label}: unfinished scaffold")
        if path.suffix != ".md" or ("assets" in path.parts and "templates" in path.parts):
            continue
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", text):
            target = target.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            dest = (path.parent / unquote(parsed.path)).resolve()
            if not dest.is_relative_to(root) or not dest.is_file():
                errors.append(f"{label}: missing/outside local link {target}")
            link_count += 1
    readme = root / "README.md"
    if readme.is_file():
        readme_text = readme.read_text(encoding="utf-8-sig")
        for folder in folders:
            if f"{folder.name}/SKILL.md" not in readme_text:
                errors.append(f"README.md: missing link for skill {folder.name}")
    guide = root / "optional/tool-companions/modern-web-guidance/SKILL.md"
    if guide.exists():
        pins = set(re.findall(r"modern-web-guidance@(\d+\.\d+\.\d+)", guide.read_text(encoding="utf-8")))
        if len(pins) != 1:
            errors.append("modern-web-guidance: expected one CLI version")
        for rel in ("README.md", "docs/skill-updates.md", "skills/web-design-evidence/SKILL.md"):
            path = root / rel
            if not path.exists():
                continue
            for line in path.read_text(encoding="utf-8").splitlines():
                if "modern web guidance" in line.lower():
                    for version in re.findall(r"\bv(\d+\.\d+\.\d+)\b", line):
                        if version not in pins:
                            errors.append(f"{rel}: guide version mismatch ({version})")
    if core_desc_chars > 3400:
        errors.append("Core descriptions exceed 3400 characters in aggregate")
    baseline = root / "skills/task-skill-router/SKILL.md"
    if baseline.is_file() and len(baseline.read_text(encoding="utf-8")) > 4800:
        errors.append("Router exceeds 4800 characters")
    telemetry = (core_count, core_desc_chars, max_desc_chars)
    return errors, len(names), link_count, telemetry


if __name__ == "__main__":
    issues, count, links, (core_n, core_c, max_c) = validate(Path(__file__).resolve().parents[1])
    for issue in issues:
        print(issue)
    print(
        f"{count} skills ({core_n} core, ~{core_c // 4} Turn-0 tok, max {max_c}c), "
        f"{links} local links, {len(issues)} errors"
    )
    sys.exit(bool(issues))
