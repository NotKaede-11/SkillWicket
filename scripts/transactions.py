"""Verified, recoverable directory swaps for bundled and external skills."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
import runpy
from pathlib import Path
import re
import shutil
import stat
from uuid import uuid4


@dataclass(frozen=True)
class Source:
    folder: Path
    origin: str
    revision: str = ""


def plain(path: Path):
    # Windows junctions can redirect reads and writes just like symlinks.
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError(f"Linked or reparse path: {path.name}")
    if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode)):
        raise ValueError(f"Unsupported file type: {path.name}")


def child(parent: Path, name: str) -> Path:
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", name):
        raise ValueError("Invalid skill name")
    if name.endswith(".") or getattr(os.path, "isreserved", lambda _: False)(name):
        raise ValueError("Reserved skill name")
    path = parent / name
    plain(path)
    return path


def digest(folder: Path, *, source=False):
    plain(folder)
    if not folder.exists():
        return None
    if not folder.is_dir():
        raise ValueError(f"Expected a skill folder: {folder.name}")
    result = sha256()
    for parent, dirs, files in os.walk(folder, onerror=_raise):
        if source and ".git" in dirs:
            dirs.remove(".git")
        dirs.sort()
        for name in dirs + sorted(files):
            path = Path(parent) / name
            if source and name == ".git":
                continue
            plain(path)
            key = path.relative_to(folder).as_posix().encode()
            result.update(len(key).to_bytes(4, "big") + key)
            if path.is_dir():
                result.update(b"D")
            else:
                data = sha256()
                with path.open("rb") as stream:
                    for block in iter(lambda: stream.read(131072), b""):
                        data.update(block)
                result.update(b"F" + data.digest())
    return result.hexdigest()


def _raise(error):
    raise error


def plan(sources, target, replacements, dry_run):
    seen, changes, conflicts = set(), [], []
    router = Path(__file__).resolve().parents[1] / "skills/task-skill-router"
    inspect = runpy.run_path(str(router / "scripts/doctor.py"))["inspect_folder"]
    for item in sources:
        folder = item.folder
        incoming = digest(folder, source=True)
        if not incoming or not (folder / "SKILL.md").is_file():
            raise ValueError(f"Missing skill definition: {folder.name}")
        text = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
        match = re.search(r"(?m)^name:[ \t]*['\"]?([\w.-]+)['\"]?[ \t]*$", text.split("\n---", 1)[0])
        if not match:
            raise ValueError(f"Missing plain skill name: {folder.name}")
        name = match[1]
        future = inspect(folder)
        if future["name"] != name or future["invocation"] == "unknown":
            raise ValueError(f"Resolve ambiguous identity or policy for {name} before installing")
        dest = child(target, name)
        if name.casefold() in seen:
            raise ValueError(f"Duplicate skill in plan: {name}")
        seen.add(name.casefold())
        src = folder.resolve()
        if dest.is_relative_to(src) or src.is_relative_to(dest):
            raise ValueError("Source and target overlap")
        before = digest(dest)
        if before == incoming:
            print(f"  [SAME] {name}")
            continue
        if before is not None:
            if not (dest / "SKILL.md").is_file() or (dest / ".git").exists():
                raise ValueError(f"{name}: refusing to replace a non-skill or separate checkout")
            current = inspect(dest)
            if current["name"] != name or current["invocation"] == "unknown":
                raise ValueError(f"Resolve ambiguous identity or policy for {name} before updating")
            if current["invocation"] == "manual-only" and future["invocation"] != "manual-only":
                if not dry_run:
                    raise ValueError(f"{name}: keep the local manual-only policy. Merge this skill separately.")
                print(f"  [BLOCKED] {name} would relax manual-only policy")
        if before and name not in replacements:
            conflicts.append(name)
            print(f"  [REVIEW] {name} differs. Compare local edits and invocation policy before --replace {name}")
        else:
            print(f"  [{'REPLACE' if before else 'CREATE'}] {name}")
        changes.append((item, dict(name=name, origin=item.origin, revision=item.revision,
                                  before=before, after=incoming)))
    if conflicts and not dry_run:
        raise ValueError("No changes applied. Review existing skills: " + ", ".join(conflicts))
    return changes


def _write(path, data):
    pending = path.with_suffix(".tmp")
    with pending.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    pending.replace(path)


def _check(path, expected):
    if digest(path) != expected:
        raise ValueError(f"Missing or changed files in {path}. Preserve edits and reconcile before retrying.")


def _recovery_steps(path):
    plain(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != 2:
        raise ValueError("Unverified legacy manifest. Inspect the backup and restore manually.")
    target = Path(data["target_dir"])
    root = path.parent
    if (not target.is_absolute() or target != target.resolve() or
            # Windows TEMP may spell a parent with an 8.3 alias. Keep checking
            # the original backup folders below so links remain forbidden.
            root.parent.resolve(strict=True) != target.parent / ".skillspindle-backups" or
            path.name != "install_manifest.json" or not re.fullmatch(r"\d{8}-\d{6}-[a-f0-9]{12}", root.name)):
        raise ValueError("Unexpected backup location")
    for folder in (root.parent, root, root / "old", root / "removed"):
        plain(folder)
    seen, steps = set(), []
    for row in data["skills"]:
        name, before, after = row["name"], row["before"], row["after"]
        dest = child(target, name)
        if name.casefold() in seen or before == after:
            raise ValueError("Invalid rollback plan")
        seen.add(name.casefold())
        for value in [after] + ([] if before is None else [before]):
            if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{64}", value):
                raise ValueError("Invalid manifest digest")
        old = child(root / "old", name)
        removed = child(root / "removed", name)
        live = digest(dest)
        if live == before:
            continue  # Already restored or never activated.
        _check(old, before)
        if live is not None:
            _check(dest, after)
            _check(removed, None)
        elif removed.exists():
            _check(removed, after)
        steps.append((dest, old, removed, before, after))
    return steps


def rollback(path: Path, dry_run=False):
    # Preflight every entry before moving one. Retain displaced versions for recovery.
    path = path.absolute()
    steps = _recovery_steps(path)
    for dest, old, removed, before, after in reversed(steps):
        print(f"  [{'RESTORE' if before else 'RETIRE'}] {dest.name}")
        if dry_run:
            continue
        if dest.exists():
            _check(dest, after)
            _check(removed, None)
            dest.rename(removed)
        if before:
            _check(old, before)
            old.rename(dest)
        _check(dest, before)
    print("Rollback preview complete." if dry_run else "Rollback complete.")


def apply(sources, target: Path, replacements=(), dry_run=False):
    plain(target)
    target = target.resolve()
    if target == target.parent or target.name in {".skillspindle-backups", ".skillspindle-upstream"}:
        raise ValueError("Choose a dedicated skills directory")
    changes = plan(sources, target, replacements, dry_run)
    if dry_run or not changes:
        return None
    target.mkdir(parents=True, exist_ok=True)
    parent = target.parent / ".skillspindle-backups"
    plain(parent)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-") + uuid4().hex[:12]
    root = parent / stamp
    root.mkdir(parents=True, mode=0o700)
    for folder in ("new", "old", "removed"):
        (root / folder).mkdir()
    for item, row in changes:
        staged = root / "new" / row["name"]
        shutil.copytree(item.folder, staged, symlinks=True, ignore=shutil.ignore_patterns(".git"))
        _check(staged, row["after"])
    manifest = root / "install_manifest.json"
    _write(manifest, {"format": 2, "target_dir": str(target),
                      "skills": [row for _, row in changes]})
    print(f"Recovery manifest: {manifest}", flush=True)
    try:
        for _, row in changes:
            name = row["name"]
            dest = child(target, name)
            _check(dest, row["before"])
            if row["before"]:
                dest.rename(root / "old" / name)
            (root / "new" / name).rename(dest)
            _check(dest, row["after"])
        (root / "complete").touch(exist_ok=False)
    except (OSError, ValueError, KeyboardInterrupt):
        rollback(manifest)
        raise
    print(f"Installed and verified {len(changes)} skills.")
    return manifest
