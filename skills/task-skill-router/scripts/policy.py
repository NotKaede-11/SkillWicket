"""Optional JSON filter for a trusted caller. No network, tool execution or config edits."""
import argparse
import json
import os
from pathlib import Path, PureWindowsPath
import stat
import sys


def require(ok):
    if not ok:
        raise ValueError("invalid request")


def unique(pairs):
    require(len(pairs) == len(dict(pairs)))
    return dict(pairs)


def command(policy, event):
    """Compare argument vectors exactly. The host owns the policy and launcher."""
    require(set(event) == {"argv"})
    with policy.open("rb") as stream:
        raw = stream.read(1048577)
    require(len(raw) <= 1048576)
    permitted = json.loads(raw)
    require(isinstance(permitted, list) and permitted)
    for argv in permitted:
        require(isinstance(argv, list) and argv)
        require(all(isinstance(a, str) and a and a.isprintable() for a in argv))
    require(event["argv"] in permitted)
    return {"decision": "allow"}


def guard(root, event, writable, protected=()):
    require(set(event) == {"action", "path"})
    action, name = event["action"], event["path"]
    require(action == "read" or (writable and action == "write"))
    require(isinstance(name, str) and name and name.isprintable())
    require(not PureWindowsPath(name).anchor and ":" not in name and "\\" not in name)
    if action == "write":
        for prefix in protected:
            parts = prefix.split("/")
            require(all(p and p.strip() == p and p not in {".", ".."} and p.isprintable()
                        and not p.endswith(".") and ":" not in p and "\\" not in p for p in parts))
            require(name.casefold().split("/")[:len(parts)] != prefix.casefold().split("/"))
    root = root.resolve(strict=True)
    require(root.is_dir() and root != root.parent)
    path = root
    for part in name.split("/"):
        lower = part.casefold()
        require(part and part.strip() == part and not part.endswith("."))
        require(not lower.startswith(".") and "~" not in part)
        require(not PureWindowsPath(part).is_reserved() if sys.version_info < (3, 13)
                else not getattr(os.path, "isreserved", lambda _: False)(part))
        require(lower not in {"credentials.json", "id_rsa", "id_ed25519", "node_modules"})
        require(not lower.endswith((".pem", ".key", ".p12", ".pfx")))
        path /= part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, "st_file_attributes", 0) & 0x400))
        require(stat.S_ISDIR(info.st_mode) or (stat.S_ISREG(info.st_mode) and info.st_nlink == 1))
    require(path.resolve().is_relative_to(root) and not path.is_dir())
    return {"decision": "allow"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    select = commands.add_parser("select", help="Filter a trusted mcpServers object on stdin")
    select.add_argument("names", nargs="+")
    decision = commands.add_parser("guard", help="Check a relative file operation on stdin")
    decision.add_argument("root", type=Path)
    decision.add_argument("--allow-write", action="store_true")
    decision.add_argument("--protect", action="append", default=[], metavar="RELATIVE")
    cmd = commands.add_parser("command", help="Match exact argv against a trusted JSON list")
    cmd.add_argument("policy", type=Path)
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read(1048577)
        require(len(data) <= 1048576)
        row = json.loads(data, object_pairs_hook=unique)
        require(isinstance(row, dict))
        if args.mode == "select":
            servers = row["mcpServers"]
            require(isinstance(servers, dict) and len(set(args.names)) == len(args.names))
            chosen = {name: servers[name] for name in args.names}
            require(all(isinstance(v, dict) and v for v in chosen.values()))
            result = {"mcpServers": chosen}
        elif args.mode == "command":
            result = command(args.policy, row)
        else:
            result = guard(args.root, row, args.allow_write, args.protect)
        print(json.dumps(result, allow_nan=False))
        return 0
    except (KeyError, ValueError, OSError, TypeError, RecursionError, RuntimeError):
        print(json.dumps({"decision": "deny"}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
