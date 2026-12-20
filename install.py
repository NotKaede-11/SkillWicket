#!/usr/bin/env python3
"""Interactive, zero-dependency installer for SkillWicket.

Copies only the skill packs you opt into, verifies SHA-256 hashes, saves
timestamped backups before overwriting, and supports --dry-run and --uninstall.
Never silently downloads third-party binaries or edits IDE configs.
"""

from __future__ import annotations

import argparse
import re
import runpy
from scripts import transactions as tx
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
        "provides": "grill-me, to-spec, to-tickets, wayfinder, handoff, triage, teach (tdd is already in SkillWicket core)",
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
        except (OSError, subprocess.TimeoutExpired):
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
    print("=== Recommended Upstream Skill Packs (Not Bundled in SkillWicket) ===")
    for key, meta in UPSTREAM_PACKS.items():
        print(f"\n- {key} — {meta['name']}")
        print(f"  Provides : {meta['provides']}")
        print(f"  Used for : {meta['use_for']}")
        print(f"  Repo URL : {meta['url']}")


def select_upstream_packs_interactive() -> list[str]:
    print("\n--- Optional: Recommended Upstream Skill Packs ---")
    print("SkillWicket stays lean by not re-bundling large third-party skill repos (TDD, Ponytail, Impeccable, DOCX/PDF, etc.).")
    if not ask_yes_no("Browse & optionally clone recommended upstream skill packs into a staging folder?", default=False):
        print("  Skipped upstream packs — continuing with SkillWicket install.")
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
                sk_dir = match.parent
                if not sk_dir.resolve().is_relative_to(repo_dir.resolve()):
                    raise ValueError("Skill outside staged repository")
                for part in (match, sk_dir, *sk_dir.parents):
                    tx.plain(part)
                    if part == repo_dir:
                        break
                if sk_dir not in seen:
                    seen.add(sk_dir)
                    found.append(sk_dir)
    return found


def upstream_sources(keys, target, pins, dry_run, auto_install, interactive):
    staging = target.parent / ".skillspindle-upstream"
    tx.plain(staging)
    selected = []
    for key in keys:
        meta = UPSTREAM_PACKS[key]
        folder = tx.child(staging, key)
        if not folder.exists():
            if dry_run:
                print(f"  [STAGE] {key}: no checkout yet. Preview again after staging to see exact files.")
                continue
            staging.mkdir(parents=True, exist_ok=True)
            subprocess.run(["git", "clone", "--depth", "1", meta["repo"], str(folder)], check=True)

        def git(*args):
            return subprocess.check_output(["git", "-C", str(folder), *args], text=True).strip()

        if (Path(git("rev-parse", "--show-toplevel")).resolve() != folder.resolve()
                or git("remote", "get-url", "origin") != meta["repo"]):
            raise ValueError(f"Unexpected staging repository for {key}")
        sha = git("rev-parse", "--verify", "HEAD")
        print(f"  [STAGED] {key} {sha}")
        if key in pins and sha != pins[key]:
            raise ValueError(f"Revision mismatch for {key}. Stage the reviewed commit explicitly.")
        if git("status", "--porcelain", "--untracked-files=all", "--ignored"):
            raise ValueError(f"Review modified or untracked staged files in {key}")
        candidates = discover_upstream_skill_dirs(folder, meta["skill_globs"])
        if not candidates:
            if auto_install:
                raise ValueError(f"No matching skills in {key}")
            print(meta["next_step"])
            continue
        if not auto_install:
            if not interactive or dry_run:
                continue
            if not ask_yes_no(f"Copy reviewed skills from {key} at {sha}?", default=False):
                continue
        if interactive and not dry_run:
            candidates = pick_subset(key, candidates)
        selected.extend(tx.Source(d, key, sha) for d in candidates)
    return selected


def run(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Interactive opt-in installer for SkillWicket.")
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
    parser.add_argument("--replace", action="append", default=[], metavar="NAME",
                        help="Replace this specific reviewed skill, preserving its original in the backup.")
    parser.add_argument("--pin", action="append", default=[], metavar="KEY=SHA",
                        help="Require a staged upstream checkout at this exact commit.")
    parser.add_argument("--doctor", action="store_true", help="Read-only skill and dependency checks.")
    parser.add_argument("--json", action="store_true", help="Machine-readable doctor or catalog output.")
    parser.add_argument("--catalog", action="store_true", help="List bundled skills without probing the host.")
    args = parser.parse_args(argv)
    if args.catalog:
        inspect = runpy.run_path(str(REPO_ROOT / "skills/task-skill-router/scripts/doctor.py"))["inspect_folder"]
        rows = []
        for pack in PACKS:
            for folder in list_pack_skills(pack):
                entry = folder / "SKILL.md"
                info = inspect(folder)
                summary = next(line.partition(":")[2].strip() for line in
                               entry.read_text(encoding="utf-8-sig").splitlines() if line.startswith("description:"))
                rows.append(dict(name=info["name"], pack=pack, invocation=info["invocation"],
                                 path=entry.relative_to(REPO_ROOT).as_posix(), description=summary))
        print(json.dumps(rows, indent=2) if args.json else "\n".join(
            f"{r['pack']}/{r['name']} [{r['invocation']}] {r['description']}" for r in rows))
        return 0
    if args.doctor:
        doctor = runpy.run_path(str(REPO_ROOT / "skills/task-skill-router/scripts/doctor.py"))
        return doctor["main"]((["--root", str(args.target)] if args.target else [])
                              + (["--json"] if args.json else []))
    if args.json:
        parser.error("--json requires --doctor or --catalog")

    if args.list_upstream:
        print_upstream_catalog()
        return 0

    if args.uninstall:
        tx.rollback(args.uninstall.expanduser(), args.dry_run)
        return 0

    if args.install_upstream and not args.clone_upstream and (args.yes or args.packs):
        raise ValueError("Select upstream packs explicitly with --clone-upstream")
    env = detect_environment()
    print("=== SkillWicket Installer ===")
    print(
        f"Detected: Python {env['python']} | Node {env['node'] or 'not found'} | "
        f"PyMuPDF {'installed' if env['pymupdf'] else 'not installed'} | "
        f"BrowserOS Neo {'port reachable (9011), host unverified' if env['neo_running'] else 'not detected'}"
    )

    non_interactive = args.yes or bool(args.packs)
    target_dir = args.target.expanduser().absolute() if args.target else (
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
    else:
        print("\nChoose which packs to install (opt out of any tool you do not use):")
        for key, meta in PACKS.items():
            skills = list_pack_skills(key)
            default_on = bool(meta["default"])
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

    pins = {}
    for requested_pin in args.pin:
        key, _, sha = requested_pin.partition("=")
        if key not in upstream_selected or key in pins or not re.fullmatch("[a-f0-9]{40}", sha):
            raise ValueError("Use --pin KEY=SHA with a selected upstream and its full lowercase commit.")
        pins[key] = sha
    if args.install_upstream and not upstream_selected:
        raise ValueError("--install-upstream requires a selected upstream pack")
    tx.plain(target_dir)
    sources = [tx.Source(sk, "bundled") for sk in selected]
    bundled_tdd = any(sk.name == "tdd" for sk in selected)
    for item in upstream_sources(upstream_selected, target_dir, pins, args.dry_run,
                                 args.install_upstream, not non_interactive):
        if bundled_tdd and item.origin == "mattpocock-skills" and item.folder.name == "tdd":
            print("  [SKIP] Extended pack tdd already selected from core.")
            continue
        sources.append(item)
    tx.apply(sources, target_dir, args.replace, args.dry_run)
    if want_pymupdf:
        cmd = [sys.executable, "-m", "pip", "install", "--user", "pymupdf"]
        print("[PIP]", " ".join(cmd))
        if not args.dry_run:
            subprocess.run(cmd, check=True)
    print_companion_notes({s.name for s in selected}, env)
    print("Dry run complete." if args.dry_run else "Start a fresh chat to verify host discovery.")
    return 0


def main(argv: list[str] | None = None) -> int:
    try:
        return run(argv)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
