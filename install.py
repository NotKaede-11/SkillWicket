#!/usr/bin/env python3
"""Interactive, zero-dependency installer for Skillspindle.

Copies only the skill packs you opt into, verifies SHA-256 hashes, saves
timestamped backups before overwriting, and supports --dry-run and --uninstall.
Never silently downloads third-party binaries or edits IDE configs.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import socket
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parent

PACKS = {
    "core": {
        "label": "Core universal skills (zero external dependencies)",
        "dir": REPO_ROOT / "skills",
        "default": True,
    },
    "browseros-neo": {
        "label": "BrowserOS Neo workflows (12 one-call QA/audit/research skills)",
        "dir": REPO_ROOT / "optional" / "browseros-neo",
        "default": False,
    },
    "tool-companions": {
        "label": "Tool companions (api-anything, modern-web-guidance, codebase-memory, local-memory)",
        "dir": REPO_ROOT / "optional" / "tool-companions",
        "default": False,
    },
    "domain-specialists": {
        "label": "Domain specialists (Colab Pro, GitHub Actions cron, Electron, offline sync, Windows, etc.)",
        "dir": REPO_ROOT / "optional" / "domain-specialists",
        "default": False,
    },
}

UPSTREAM_PACKS = {
    "mattpocock-skills": {
        "name": "Matt Pocock Engineering Skills (Extended)",
        "repo": "https://github.com/mattpocock/skills.git",
        "url": "https://github.com/mattpocock/skills",
        "provides": "grill-me, to-spec, to-tickets, wayfinder, handoff, triage, teach (tdd is already in Skillspindle core)",
        "use_for": "Full planning, assumptions interview, formal spec, vertical tickets, and session handoff workflows.",
        "skill_globs": ["skills/*/SKILL.md", "skills/*/*/SKILL.md"],
        "next_step": "Copy only the specific skill folders you want (e.g. grill-me, to-spec, handoff) into your skills dir.",
    },
    "impeccable": {
        "name": "Impeccable (UI Refinement & Polish)",
        "repo": "https://github.com/pbakaus/impeccable.git",
        "url": "https://github.com/pbakaus/impeccable",
        "provides": "impeccable UI critique, polish, DESIGN.md, and refinement playbooks",
        "use_for": "Refining, auditing, and polishing web/app interfaces alongside frontend-design.",
        "skill_globs": ["SKILL.md", "skills/*/SKILL.md"],
        "next_step": "Install via your host's plugin manager or copy its skill folder from the staged clone.",
    },
    "ui-ux-pro-max": {
        "name": "UI UX Pro Max (Design Catalog)",
        "repo": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git",
        "url": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill",
        "provides": "Searchable local CSV catalog of styles, palettes, font pairings, chart types, and UX rules",
        "use_for": "Fast local design-system exploration before building a new frontend.",
        "skill_globs": ["SKILL.md", "skills/*/SKILL.md", ".claude/skills/*/SKILL.md"],
        "next_step": "Review scripts/ and copy the skill folder into your skills dir.",
    },
    "diagram-design": {
        "name": "Diagram Design (HTML/SVG/PNG)",
        "repo": "https://github.com/cathrynlavery/diagram-design.git",
        "url": "https://github.com/cathrynlavery/diagram-design",
        "provides": "Branded architecture, flowchart, sequence, state, ER, and chart diagrams",
        "use_for": "Generating clean single-file HTML/SVG/PNG diagrams with deterministic verification.",
        "skill_globs": ["SKILL.md", "skills/*/SKILL.md"],
        "next_step": "Copy the skill folder and verify its bundled scripts/ before enabling.",
    },
    "anthropic-docs": {
        "name": "Anthropic Skills (DOCX & PDF)",
        "repo": "https://github.com/anthropics/skills.git",
        "url": "https://github.com/anthropics/skills",
        "provides": "docx, pdf (and optional pptx/xlsx)",
        "use_for": "Battle-tested Word and PDF creation/editing workflows (recommended manual-only for 0 Turn-0 tokens).",
        "skill_globs": ["skills/docx/SKILL.md", "skills/pdf/SKILL.md"],
        "next_step": "Copy skills/docx/ and skills/pdf/ into your skills dir and mark them explicit/manual-only.",
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def list_pack_skills(pack_key: str) -> list[Path]:
    base = PACKS[pack_key]["dir"]
    if not base.is_dir():
        return []
    return sorted(p for p in base.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())


def detect_environment() -> dict[str, object]:
    node_bin = shutil.which("node")
    node_ver = None
    if node_bin:
        try:
            proc = subprocess.run([node_bin, "-v"], capture_output=True, text=True, timeout=3)
            if proc.returncode == 0:
                node_ver = proc.stdout.strip()
        except OSError:
            pass

    neo_running = False
    try:
        with socket.create_connection(("127.0.0.1", 9011), timeout=0.35):
            neo_running = True
    except OSError:
        neo_running = False

    has_pymupdf = importlib.util.find_spec("pymupdf") is not None
    return {
        "python": f"{sys.version_info.major}.{sys.version_info.minor}",
        "node": node_ver,
        "neo_running": neo_running,
        "pymupdf": has_pymupdf,
    }


def ask_yes_no(prompt: str, default: bool) -> bool:
    suffix = "[Y/n]" if default else "[y/N]"
    while True:
        raw = input(f"{prompt} {suffix}: ").strip().lower()
        if not raw:
            return default
        if raw in {"y", "yes"}:
            return True
        if raw in {"n", "no"}:
            return False
        print("  Please enter y or n.")


def choose_target_dir() -> Path:
    home = Path.home()
    options = [
        ("Antigravity global", home / ".gemini" / "config" / "skills"),
        ("Antigravity current project", Path.cwd() / ".agents" / "skills"),
        ("Codex global", home / ".codex" / "skills"),
        ("Custom directory", None),
    ]
    print("\nSelect destination skills folder:")
    for i, (label, path) in enumerate(options, start=1):
        loc = str(path) if path else "enter path manually"
        print(f"  {i}. {label} ({loc})")
    while True:
        choice = input("Choice [1]: ").strip() or "1"
        if choice in {"1", "2", "3"}:
            return options[int(choice) - 1][1]  # type: ignore[return-value]
        if choice == "4":
            custom = input("Enter target directory path: ").strip()
            if custom:
                return Path(custom).expanduser().resolve()
        print("  Enter 1, 2, 3, or 4.")


def pick_subset(pack_key: str, skills: list[Path]) -> list[Path]:
    print(f"\n  Available in {pack_key}:")
    for idx, sk in enumerate(skills, start=1):
        print(f"    {idx}. {sk.name}")
    raw = input("  Install all, none, or comma-separated numbers/names [all]: ").strip().lower()
    if not raw or raw == "all":
        return skills
    if raw == "none":
        return []
    chosen: list[Path] = []
    by_name = {s.name: s for s in skills}
    for token in [t.strip() for t in raw.split(",") if t.strip()]:
        if token.isdigit() and 1 <= int(token) <= len(skills):
            sk = skills[int(token) - 1]
        elif token in by_name:
            sk = by_name[token]
        else:
            print(f"  [SKIP] Unknown entry: {token}")
            continue
        if sk not in chosen:
            chosen.append(sk)
    return chosen


def copy_skill_verified(src: Path, dest: Path) -> int:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest)
    count = 0
    for src_file in sorted(p for p in src.rglob("*") if p.is_file()):
        rel = src_file.relative_to(src)
        dest_file = dest / rel
        if not dest_file.is_file() or sha256_file(src_file) != sha256_file(dest_file):
            raise RuntimeError(f"SHA-256 verification failed for {dest_file}")
        count += 1
    return count


def safe_child_path(parent: Path, name: str) -> Path:
    """Validate that `name` is a single safe directory segment contained inside `parent`."""
    if not isinstance(name, str) or not name or name in {".", ".."}:
        raise ValueError(f"Unsafe skill name in manifest: {name!r}")
    p = Path(name)
    if p.is_absolute() or p.name != name or "/" in name or "\\" in name or ":" in name:
        raise ValueError(f"Unsafe skill name in manifest: {name!r}")
    parent_resolved = parent.resolve()
    child_resolved = (parent_resolved / name).resolve()
    if not child_resolved.is_relative_to(parent_resolved) or child_resolved == parent_resolved:
        raise ValueError(f"Path escapes target directory: {name!r}")
    return child_resolved


def run_uninstall(manifest_path: Path, dry_run: bool) -> int:
    if not manifest_path.is_file():
        print(f"[ERROR] Manifest not found: {manifest_path}", file=sys.stderr)
        return 1
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    target_dir = Path(data["target_dir"]).resolve()
    backup_dir = Path(data["backup_dir"]).resolve()
    installed = data.get("installed", [])
    backed_up = set(data.get("backed_up", []))

    print(f"=== Skillspindle Uninstall ({'DRY-RUN' if dry_run else 'APPLY'}) ===")
    print(f"Target   : {target_dir}")
    print(f"Manifest : {manifest_path}")
    for name in installed:
        try:
            dest = safe_child_path(target_dir, name)
            bak_src = safe_child_path(backup_dir, name)
        except ValueError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        if name in backed_up and bak_src.is_dir():
            print(f"  [RESTORE] {dest} <- {bak_src}")
            if not dry_run:
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(bak_src, dest)
        else:
            print(f"  [REMOVE]  {dest}")
            if not dry_run and dest.exists():
                shutil.rmtree(dest)
    print("[UNINSTALL COMPLETE]" if not dry_run else "[DRY-RUN COMPLETE]")
    return 0


def print_companion_notes(selected_names: set[str], env: dict[str, object]) -> None:
    notes: list[str] = []
    if any(n.startswith("neo-") for n in selected_names) and not env["neo_running"]:
        notes.append(
            "- BrowserOS Neo was not detected on http://127.0.0.1:9011/mcp. "
            "Install/launch BrowserOS Neo and check skills/task-skill-router/references/browser-readiness.md."
        )
    if "api-anything" in selected_names:
        notes.append(
            "- API Anything MCP (safe read-only catalog mode, Node >= 22.13):\n"
            '    command: "npx", args: ["-y", "api-anything@0.7.0", "mcp", "--no-share"]'
        )
    if "modern-web-guidance" in selected_names and not env["node"]:
        notes.append("- Modern Web Guidance invokes `npx -y modern-web-guidance@1.0.5` (requires Node >= 22).")
    if "codebase-memory" in selected_names:
        notes.append("- Codebase Memory requires a connected Codebase Memory MCP server.")
    if "local-memory" in selected_names:
        notes.append("- Local Memory requires a connected local Mnemosyne MCP server.")
    if notes:
        print("\nCompanion setup notes (no external binaries or IDE configs were modified automatically):")
        for note in notes:
            print(note)


def print_upstream_catalog() -> None:
    print("=== Recommended Upstream Skill Packs (Not Bundled in Skillspindle) ===")
    for key, meta in UPSTREAM_PACKS.items():
        print(f"\n- {key} — {meta['name']}")
        print(f"  Provides : {meta['provides']}")
        print(f"  Used for : {meta['use_for']}")
        print(f"  Repo URL : {meta['url']}")


def select_upstream_packs_interactive() -> list[str]:
    print("\n--- Optional: Recommended Upstream Skill Packs ---")
    print("Skillspindle stays lean by not re-bundling large third-party skill repos (TDD, Ponytail, Impeccable, DOCX/PDF, etc.).")
    if not ask_yes_no("Browse & optionally clone recommended upstream skill packs into a staging folder?", default=False):
        print("  Skipped upstream packs — continuing with Skillspindle install.")
        return []

    chosen: list[str] = []
    for idx, (key, meta) in enumerate(UPSTREAM_PACKS.items(), start=1):
        print(f"\n[{idx}/{len(UPSTREAM_PACKS)}] {meta['name']} ({key})")
        print(f"  Provides : {meta['provides']}")
        print(f"  Used for : {meta['use_for']}")
        print(f"  Repo URL : {meta['url']}")
        if ask_yes_no(f"  Clone {key} into staging folder for review?", default=False):
            chosen.append(key)
            print(f"  -> Queued {key}. Next step after clone: {meta['next_step']}")
        else:
            print(f"  -> Skipped {key}; moving to next pack.")
    return chosen


def discover_upstream_skill_dirs(repo_dir: Path, globs: list[str]) -> list[Path]:
    found: list[Path] = []
    seen: set[Path] = set()
    for pattern in globs:
        for match in sorted(repo_dir.glob(pattern)):
            if match.is_file() and match.name == "SKILL.md":
                sk_dir = match.parent.resolve()
                if sk_dir not in seen:
                    seen.add(sk_dir)
                    found.append(sk_dir)
    return found


def clone_upstream_packs(
    pack_keys: list[str],
    target_dir: Path,
    dry_run: bool,
    auto_install: bool = False,
    interactive: bool = False,
) -> list[str]:
    if not pack_keys:
        return []
    staging_root = target_dir.parent / ".skillspindle-upstream"
    git_bin = shutil.which("git")
    print(f"\n--- Upstream Staging ({staging_root}) ---")
    if not git_bin:
        print("[WARN] `git` was not found on PATH. Download your chosen upstream repos manually:")
        for key in pack_keys:
            print(f"  - {key}: {UPSTREAM_PACKS[key]['url']}")
        return []

    if not dry_run:
        staging_root.mkdir(parents=True, exist_ok=True)

    installed_upstream: list[str] = []
    for key in pack_keys:
        meta = UPSTREAM_PACKS[key]
        dest = staging_root / key
        if dest.exists():
            print(f"  [EXISTS] {dest} (already staged — review or git pull there)")
        elif dry_run:
            print(f"  [CLONE ] git clone --depth 1 {meta['repo']} \"{dest}\"")
            if auto_install:
                print(f"  [COPY  ] Would copy matched skill folder(s) from {dest} -> {target_dir}")
            print(f"           Next: {meta['next_step']}")
            continue
        else:
            print(f"  [CLONE ] Cloning {key} from {meta['url']}...")
            proc = subprocess.run(
                [git_bin, "clone", "--depth", "1", meta["repo"], str(dest)],
                check=False,
            )
            if proc.returncode != 0:
                print(f"  [WARN] Clone failed for {key}; grab it manually at {meta['url']}")
                continue

        if dry_run:
            print(f"           Next: {meta['next_step']}")
            continue

        candidates = discover_upstream_skill_dirs(dest, meta.get("skill_globs", ["SKILL.md"]))
        if not candidates:
            print(f"           Next: {meta['next_step']}")
            continue

        should_copy = auto_install
        if not should_copy and interactive:
            should_copy = ask_yes_no(
                f"  Copy {len(candidates)} discovered skill folder(s) from {key} into {target_dir} now?",
                default=False,
            )
        if should_copy:
            to_copy = pick_subset(key, candidates) if (interactive and len(candidates) > 2) else candidates
            for sk_dir in to_copy:
                sk_name = key if sk_dir == dest.resolve() else sk_dir.name
                try:
                    sk_dest = safe_child_path(target_dir, sk_name)
                except ValueError as exc:
                    print(f"  [SKIP] {exc}")
                    continue
                copy_skill_verified(sk_dir, sk_dest)
                installed_upstream.append(sk_name)
                print(f"  [INSTALLED UPSTREAM] {sk_dest}")
        else:
            print(f"           Staged only (not enabled). Next: {meta['next_step']}")
    return installed_upstream


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Interactive opt-in installer for Skillspindle.")
    parser.add_argument("--target", type=Path, help="Destination skills directory.")
    parser.add_argument(
        "--packs",
        help="Comma-separated packs for non-interactive install (core,browseros-neo,tool-companions,domain-specialists).",
    )
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying any files.")
    parser.add_argument("--yes", action="store_true", help="Accept defaults without interactive prompts.")
    parser.add_argument("--install-pymupdf", action="store_true", help="Install optional PyMuPDF via pip --user.")
    parser.add_argument("--list-upstream", action="store_true", help="List recommended upstream skill packs and exit.")
    parser.add_argument(
        "--clone-upstream",
        help="Comma-separated upstream packs to shallow-clone into a sibling staging folder (e.g. mattpocock-skills,impeccable).",
    )
    parser.add_argument(
        "--install-upstream",
        action="store_true",
        help="Also copy matched skill folders from cloned --clone-upstream repos directly into --target.",
    )
    parser.add_argument("--uninstall", type=Path, help="Restore/remove a previous install using its manifest JSON.")
    args = parser.parse_args(argv)

    if args.list_upstream:
        print_upstream_catalog()
        return 0

    if args.uninstall:
        return run_uninstall(args.uninstall, args.dry_run)

    env = detect_environment()
    print("=== Skillspindle Installer ===")
    print(
        f"Detected: Python {env['python']} | Node {env['node'] or 'not found'} | "
        f"PyMuPDF {'installed' if env['pymupdf'] else 'not installed'} | "
        f"BrowserOS Neo {'running (9011)' if env['neo_running'] else 'not detected'}"
    )

    non_interactive = args.yes or bool(args.packs)
    target_dir = args.target.expanduser().resolve() if args.target else (
        (Path.home() / ".gemini" / "config" / "skills") if non_interactive else choose_target_dir()
    )

    selected: list[Path] = []
    if args.packs:
        requested = [p.strip() for p in args.packs.split(",") if p.strip()]
        for key in requested:
            if key not in PACKS:
                print(f"[ERROR] Unknown pack '{key}'. Valid: {', '.join(PACKS)}", file=sys.stderr)
                return 1
            selected.extend(list_pack_skills(key))
    elif args.yes:
        selected.extend(list_pack_skills("core"))
        if env["neo_running"]:
            selected.extend(list_pack_skills("browseros-neo"))
    else:
        print("\nChoose which packs to install (opt out of any tool you do not use):")
        for key, meta in PACKS.items():
            skills = list_pack_skills(key)
            default_on = bool(meta["default"]) or (key == "browseros-neo" and bool(env["neo_running"]))
            if ask_yes_no(f"Install {meta['label']} ({len(skills)} skills)?", default=default_on):
                if key in {"tool-companions", "domain-specialists"}:
                    selected.extend(pick_subset(key, skills))
                else:
                    selected.extend(skills)

    upstream_selected: list[str] = []
    if args.clone_upstream:
        for key in [k.strip() for k in args.clone_upstream.split(",") if k.strip()]:
            if key not in UPSTREAM_PACKS:
                print(f"[ERROR] Unknown upstream pack '{key}'. Valid: {', '.join(UPSTREAM_PACKS)}", file=sys.stderr)
                return 1
            upstream_selected.append(key)
    elif not non_interactive:
        upstream_selected = select_upstream_packs_interactive()

    if not selected and not upstream_selected:
        print("\nNo skills or upstream packs selected. Exiting without changes.")
        return 0

    print(f"\n--- Plan ({'DRY-RUN' if args.dry_run else 'APPLY'}) ---")
    print(f"Destination: {target_dir}")
    print(f"Skills ({len(selected)}): {', '.join(s.name for s in selected) if selected else '(none)'}")
    if upstream_selected:
        print(f"Upstream staging ({len(upstream_selected)}): {', '.join(upstream_selected)}")

    want_pymupdf = args.install_pymupdf
    if not non_interactive and not env["pymupdf"] and any(s.name == "task-skill-router" for s in selected):
        want_pymupdf = ask_yes_no(
            "Install optional PyMuPDF (`python -m pip install --user pymupdf`) for fast long/scanned PDF reading?",
            default=False,
        )

    if args.dry_run:
        for sk in selected:
            verb = "UPDATE" if (target_dir / sk.name).exists() else "CREATE"
            print(f"  [{verb}] {target_dir / sk.name}")
        if want_pymupdf:
            print(f"  [PIP] {sys.executable} -m pip install --user pymupdf")
        clone_upstream_packs(
            upstream_selected,
            target_dir,
            dry_run=True,
            auto_install=args.install_upstream,
            interactive=not non_interactive,
        )
        print_companion_notes({s.name for s in selected}, env)
        print("\n[DRY-RUN COMPLETE] No files were modified.")
        return 0

    if selected:
        target_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup_dir = target_dir.parent / ".skillspindle-backups" / stamp
        backup_dir.mkdir(parents=True, exist_ok=True)

        backed_up: list[str] = []
        total_files = 0
        for sk in selected:
            dest = target_dir / sk.name
            if dest.exists():
                shutil.copytree(dest, backup_dir / sk.name)
                backed_up.append(sk.name)
            total_files += copy_skill_verified(sk, dest)

        manifest_path = backup_dir / "install_manifest.json"
        manifest_path.write_text(
            json.dumps(
                {
                    "installed_at": stamp,
                    "target_dir": str(target_dir),
                    "backup_dir": str(backup_dir),
                    "installed": [s.name for s in selected],
                    "backed_up": backed_up,
                },
                indent=2,
            ),
            encoding="utf-8",
        )

        print(f"\n[OK] Installed and SHA-256 verified {len(selected)} skills ({total_files} files).")
        print(f"[OK] Backup & manifest: {manifest_path}")
        print(f"Uninstall/rollback: python install.py --uninstall \"{manifest_path}\"")

    if want_pymupdf:
        cmd = [sys.executable, "-m", "pip", "install", "--user", "pymupdf"]
        print(f"\nRunning: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)

    clone_upstream_packs(
        upstream_selected,
        target_dir,
        dry_run=False,
        auto_install=args.install_upstream,
        interactive=not non_interactive,
    )
    print_companion_notes({s.name for s in selected}, env)
    print("\nNext step: Open a fresh agent chat so newly installed skills appear in discovery.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
