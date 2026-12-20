"""Read-only, local skill metadata diagnostics. No tool activation or network."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys


def inspect_folder(folder):
    entry = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
    ui = folder / "agents/openai.yaml"
    adapter = ui.read_text(encoding="utf-8-sig") if ui.is_file() else ""
    parts = entry.split("\n---", 1)
    meta = parts[0] if entry.startswith("---\n") and len(parts) == 2 else ""
    match = re.search(r"(?m)^name:[ \t]*['\"]?([\w.-]+)", meta)
    flags = re.findall(r"(?m)^disable-model-invocation:\s*([^\n#]+)", meta)
    implicit = re.findall(r"(?m)^\s*allow_implicit_invocation:\s*([^\n#]+)", adapter)
    values = [v.strip().strip("'\"").lower() for v in flags + implicit]
    policy = "auto-eligible"
    if (not match or len(flags) > 1 or len(implicit) > 1 or set(values) - {"true", "false"}
            or meta.count("disable-model-invocation") != len(flags)
            or adapter.count("allow_implicit_invocation") != len(implicit)
            or len(re.findall(r"(?m)^name:", meta)) != 1):
        policy = "unknown"
    elif (flags and values[0] == "true") or (implicit and values[-1] == "false"):
        policy = "manual-only"
    missing = []
    for ref in set(re.findall(r"\]\(((?:references|scripts|assets)/[^)#]+)", entry)):
        candidate = (folder / ref).resolve()
        if not candidate.is_relative_to(folder.resolve()) or not (candidate.is_dir() if ref.endswith("/") else candidate.is_file()):
            missing.append(ref)
    return dict(name=match[1] if match else folder.name, invocation=policy,
                entry_hash=hashlib.sha256(entry.encode()).hexdigest(),
                adapter_hash=hashlib.sha256(adapter.encode()).hexdigest(),
                missing=sorted(missing), path=str(folder))


def inventory(roots):
    rows, errors, seen = [], [], set()
    for root in roots:
        if not root.is_dir():
            errors.append(f"Missing root: {root}")
            continue
        for folder in sorted(root.iterdir()):
            if folder.name.startswith(".") or not (folder / "SKILL.md").is_file():
                continue
            try:
                if folder.resolve() in seen:
                    continue
                seen.add(folder.resolve())
                rows.append(inspect_folder(folder))
            except (OSError, UnicodeError) as exc:
                errors.append(str(exc))
    groups = defaultdict(list)
    for row in rows:
        groups[row["name"].casefold()].append(row)
    duplicates = {}
    for name, group in groups.items():
        if len(group) > 1:
            policy = {item["invocation"] for item in group}
            signatures = {(r["entry_hash"], r["adapter_hash"]) for r in group}
            duplicates[name] = ("policy conflict" if len(policy) > 1 else
                                "different instructions or metadata" if len(signatures) > 1 else "same entry and metadata")
    return dict(skills=rows, counts=Counter(r["invocation"] for r in rows),
                distinct=len(groups), duplicates=duplicates, errors=errors,
                executables={name: bool(shutil.which(name)) for name in ("git", "node", "python", "uv", "rg")},
                host="unverified: use the live catalog and a read-only capability check")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, action="append", help="Direct skill folder parent. Repeat for overlaps.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    here = Path(__file__).resolve().parents[2]
    if args.root:
        roots = [r.expanduser() for r in args.root]
    elif here == (home / "skills").resolve():
        roots = [here]
        shared = Path.home() / ".agents/skills"
        if shared.is_dir():
            roots.append(shared)
    else:
        roots = [here]  # From a checkout, inspect only the checkout's core skills.
    report = inventory(roots)
    if not roots or not report["skills"]:
        report["errors"].append("No skills found. Specify a directory containing skill folders.")
    problems = [row for row in report["skills"] if row["missing"] or row["invocation"] == "unknown"]
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['distinct']} names, {len(report['skills'])} folders. {dict(report['counts'])}")
        print("Executables on PATH:", report["executables"], "\nHost:", report["host"])
        for name, reason in report["duplicates"].items():
            print(f"Review {name}: {reason}. Keep the active host path and explicit invocation rules.")
        for row in problems:
            print(row["name"], row["invocation"], row["missing"])
        for issue in report["errors"]:
            print(issue)
    return int(bool(problems or report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
