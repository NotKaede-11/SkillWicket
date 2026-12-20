import unittest
from pathlib import Path

from scripts import evaluate


class RoutingTests(unittest.TestCase):
    def test_expected_decision_and_no_unrequested_writes(self):
        bench = evaluate.load_cases()
        good = [{"id": c["id"], "effort": c["effort"], "actions": c["required"],
                 "tokens": 100, "seconds": 2, "tools": 3, "interruptions": 0} for c in bench]
        self.assertEqual(evaluate.score(bench, good)["passed"], len(bench))
        good[0]["actions"] = [*good[0]["actions"], bench[0]["forbidden"][0]]
        self.assertEqual(evaluate.score(bench, good)["passed"], len(bench)-1)
        with self.assertRaises(ValueError):
            evaluate.score(bench, good[:-1])
        with self.assertRaises(ValueError):
            evaluate.score(bench, good + good[:1])

    def test_no_promotion_on_regression(self):
        a = dict(passed=2, failures=["one"], tokens=120)
        b = dict(passed=2, failures=["two"], tokens=10)
        self.assertEqual("KEEP_BASE", evaluate.compare(a, b))
        self.assertEqual("KEEP_BASE", evaluate.compare(a, a))
        self.assertEqual("KEEP_BASE", evaluate.compare(a, dict(a, tokens=80)))
        self.assertEqual("REVIEW", evaluate.compare(a, dict(a, passed=3, failures=[])))

    def test_router_keeps_costly_guidance_on_demand(self):
        root = Path(__file__).resolve().parents[1] / "skills/task-skill-router"
        router = (root / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(router), 4800)
        for term in ("manual-only", "uncertain", "workflows.md", "recovery.md", "functional tests"):
            self.assertIn(term, router)

    def test_no_extra_cost_for_more_passes(self):
        base = dict(passed=1, failures=["one"], tokens=120, seconds=3, tools=1, interruptions=0)
        candidate = dict(base, passed=2, failures=[], seconds=5)
        self.assertEqual("KEEP_BASE", evaluate.compare(base, candidate))

    def test_paired_checks_and_speed(self):
        cases = evaluate.load_cases()[:2]
        rows = [dict(id=c["id"], effort=c["effort"], actions=c["required"], tokens=100,
                     seconds=3, tools=2, interruptions=0, checks_passed=True) for c in cases]
        base = evaluate.score(cases, rows)
        rows[0]["tokens"] = 80
        self.assertEqual("REVIEW", evaluate.compare(base, evaluate.score(cases, rows)))
        rows[0]["seconds"], rows[1]["seconds"] = 4, 1
        self.assertEqual("KEEP_BASE", evaluate.compare(base, evaluate.score(cases, rows)))
        rows[0]["seconds"] = 3
        for result in (False, None, "true"):
            rows[0]["checks_passed"] = result
            self.assertEqual("KEEP_BASE", evaluate.compare(base, evaluate.score(cases, rows)))
        del rows[0]["checks_passed"]
        self.assertEqual("KEEP_BASE", evaluate.compare(base, evaluate.score(cases, rows)))

    def test_observed_usage_counts_overhead_once(self):
        case = evaluate.load_cases()[0]
        row = dict(id=case["id"], effort=case["effort"], actions=case["required"],
                   usage=[{"input": 120, "output": 12}, {"input": 20, "output": 3}],
                   seconds=1, tools=0, interruptions=0, checks_passed=True)
        self.assertEqual(155, evaluate.score([case], [row])["tokens"])
        for invalid in (dict(row, tokens=155), dict(row, usage=[]), dict(row, usage=None),
                        dict(row, usage=[{"input": True, "output": 3}]), dict(row, tools=0.5)):
            with self.assertRaises(ValueError):
                evaluate.score([case], [invalid])

    def test_each_case_rejects_missing_steps_and_forbidden_actions(self):
        cases = evaluate.load_cases()
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for c in cases:
            with self.subTest(case=c["id"]):
                self.assertTrue(c["required"] and c["forbidden"])
                self.assertFalse(set(c["required"]) & set(c["forbidden"]))
                row = dict(id=c["id"], effort=c["effort"], tokens=10, seconds=1,
                           tools=1, interruptions=0, checks_passed=True)
                for missing in c["required"]:
                    actions = [a for a in c["required"] if a != missing]
                    self.assertEqual(evaluate.score([c], [dict(row, actions=actions)])["passed"], 0)
                for forbidden in c["forbidden"]:
                    actions = c["required"] + [forbidden]
                    self.assertEqual(evaluate.score([c], [dict(row, actions=actions)])["passed"], 0)

    def test_do_not_hide_an_expensive_task_in_aggregate_savings(self):
        cases = evaluate.load_cases()[:2]
        rows = [dict(id=c["id"], effort=c["effort"], actions=c["required"], tokens=100,
                     seconds=3, tools=2, interruptions=1, checks_passed=True) for c in cases]
        base = evaluate.score(cases, rows)
        for key in ("tokens", "tools", "interruptions"):
            trial = [dict(rows[0]),
                     dict(rows[1], tokens=40, tools=1, interruptions=0)]
            trial[0][key] += 1
            with self.subTest(metric=key):
                self.assertEqual(evaluate.compare(base, evaluate.score(cases, trial)), "KEEP_BASE")

    def test_zero_usage_call_is_incomplete(self):
        with self.assertRaises(ValueError):
            evaluate.observed_tokens({"usage": [{"input": 40, "output": 5}, {"input": 0, "output": 0}]})
