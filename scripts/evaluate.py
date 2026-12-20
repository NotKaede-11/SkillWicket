"""Score labeled observations from comparable runs. Never executes submitted data."""
import argparse
import json
import math
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "tests/routing-cases.json"
METRICS = ("tokens", "seconds", "tools", "interruptions")


def load_cases():
    return json.loads(CASES.read_text(encoding="utf-8"))


def observed_tokens(row):
    """Use a host total or disjoint request counters, never both."""
    if ("tokens" in row) == ("usage" in row):
        raise ValueError("Supply either tokens or usage")
    if "tokens" in row:
        return row["tokens"]
    calls = row["usage"]
    if not isinstance(calls, list) or not calls:
        raise ValueError("Expected nonempty usage")
    total = 0
    for call in calls:
        if (not isinstance(call, dict) or set(call) != {"input", "output"}
                or any(type(v) is not int or v < 0 for v in call.values())):
            raise ValueError("Expected inclusive input and output token counts")
        if not any(call.values()):
            raise ValueError("A request without usage cannot establish savings")
        total += call["input"] + call["output"]
    return total


def score(cases, rows):
    expected = {c["id"]: c for c in cases}
    if not cases or len(expected) != len(cases) or len(rows) != len(expected) or {r["id"] for r in rows} != expected.keys():
        raise ValueError("Require exactly one observation per case in the chosen split.")
    failures, unverified, timings = [], [], {}
    totals = dict.fromkeys(METRICS, 0)
    per_case = {}
    for row in rows:
        usage = {}
        c = expected[row["id"]]
        if not isinstance(row["actions"], list) or not all(isinstance(x, str) for x in row["actions"]):
            raise ValueError("Expected action labels")
        actions = set(row["actions"])
        if (row["effort"] != c["effort"] or not set(c["required"]) <= actions
                or actions.intersection(c["forbidden"])):
            failures.append(c["id"])
        if row.get("checks_passed") is not True:
            unverified.append(c["id"])
        for key in METRICS:
            value = observed_tokens(row) if key == "tokens" else row[key]
            if (type(value) not in (int, float) or not math.isfinite(value) or value < 0
                    or (key != "seconds" and type(value) is not int)
                    or (key in ("tokens", "seconds") and value == 0)):
                raise ValueError(f"Invalid {key}")
            totals[key] += value
            usage[key] = value
        per_case[c["id"]] = usage
        timings[c["id"]] = row["seconds"]
    return dict(passed=len(rows)-len(failures), failures=sorted(failures),
                unverified=sorted(unverified), timings=timings, per_case=per_case, **totals)


def compare(base, candidate):
    if base.get("unverified") or candidate.get("unverified") or candidate["failures"]:
        return "KEEP_BASE"
    previous, current = base.get("per_case", {}), candidate.get("per_case", {})
    if previous.keys() != current.keys():
        return "KEEP_BASE"
    if any(current[k][m] > previous[k][m] for k in previous for m in METRICS):
        return "KEEP_BASE"
    old, new = base.get("timings", {}), candidate.get("timings", {})
    if old.keys() != new.keys() or any(new[k] > old[k] for k in old):
        return "KEEP_BASE"
    if any(candidate.get(m, 0) > base.get(m, 0) for m in METRICS):
        return "KEEP_BASE"
    improved = (candidate["passed"] > base["passed"] or candidate["tokens"] < base["tokens"]
                or candidate.get("seconds", 0) < base.get("seconds", 0))
    return "REVIEW" if improved else "KEEP_BASE"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=["dev", "holdout"], default="dev")
    parser.add_argument("--prompts", action="store_true")
    parser.add_argument("--base", type=Path)
    parser.add_argument("--candidate", type=Path)
    args = parser.parse_args()
    cases = [c for c in load_cases() if c["split"] == args.split]
    if args.prompts:
        print(json.dumps([{k: c[k] for k in ("id", "prompt")} for c in cases], indent=2))
        return
    if not args.base or not args.candidate:
        parser.error("Supply --prompts or both --base and --candidate")
    try:
        results = [score(cases, json.loads(p.read_text(encoding="utf-8-sig")))
                   for p in (args.base, args.candidate)]
    except (OSError, KeyError, ValueError, TypeError, AttributeError, OverflowError) as error:
        parser.error(f"Invalid observation file: {error}")
    print(json.dumps(dict(split=args.split, base=results[0], candidate=results[1],
                          delta={key: results[1][key] - results[0][key] for key in METRICS},
                          decision=compare(*results)), indent=2))


if __name__ == "__main__":
    main()
