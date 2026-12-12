"""Local projections are disposable and have no scheduling authority."""
from copy import deepcopy
from hashlib import sha256
import json
import unittest

from tools import research_rotation_view as view


STAMP = "2026-12-02T23:39:31Z"
NOTE = "https://github.com/awdawmip/enterprise-math/blob/" + "a" * 40 + "/research_notes/p/test.md"


def blob(data):
    return json.dumps(data, ensure_ascii=False).encode("utf8")


def task(tid, kind="RESEARCH", state="NEEDS_DISPATCH"):
    return dict(task_id=tid, publication_id="TP2-" + tid, kind=kind, dispatch_state=state)


class Projection(unittest.TestCase):
    def setUp(self):
        def group(k):
            return dict(mother_problem_id=k, title=k, group_kind="SCIENTIFIC", status="OPEN")
        self.m = dict(schema=view.policy.MAP_SCHEMA, as_of=STAMP, inventory_snapshot_id="INV-T",
                      groups=list(map(group, "ABCDE")), task_assignments={})
        a, b, c, d, e = self.m["groups"]
        b.update(display_title_zh="第二题", evidence=[NOTE],
                 research_update=dict(status="AUTHOR_EVIDENCE", at=STAMP, source=NOTE,
                                      summary_zh="一项有限核验", service_credit=False))
        c.update(available_for_budget=False, evidence=["proof"], availability_reason="wait",
                 recheck_after=STAMP)
        d["group_kind"] = "GOVERNANCE"
        e.update(portable_frontier=dict(unit="U", bounded_next_action_and_acceptance="Check U",
                                        native_claim_or_result_granted=False))
        r = self.m["task_assignments"]
        self.rows = []
        for n in range(9):
            t = "T" + str(n)
            item = task(t, "GOVERNANCE" if n == 7 else "RESEARCH",
                        "AWAITING_REVIEW" if n == 8 else "NEEDS_DISPATCH")
            pid = item["publication_id"]
            self.rows.append(item)
            r[t] = dict(status="MAPPED", kind=item["kind"], mother_problem_id="AAAAAABDB"[n],
                        publication_id=pid, source_ref=f"research_task_records/{t}/{pid}.json")
        self.ledger = view.policy.new_ledger("TEST", STAMP)
        for mid, state in zip("ABC", ["YIELDED", "STARTED", "CANCELLED"]):
            wid, run = "WORKER-" + mid, "RUN-" + mid
            self.ledger["groups"][mid] = dict(served_slots=int(state == "YIELDED"),
                                                inflight_slots=int(state == "STARTED"))
            self.ledger["runs"][run] = dict(run_id=run, worker_id=wid, mother_problem_id=mid,
                                              state=state, ended_at=STAMP, private="NEVER_COPY")
        self.ledger["active_run_by_worker"]["WORKER-B"] = "RUN-B"

    def build(self):
        return view.build(blob(self.m), blob(self.ledger))

    def test_children_review_and_evidence_do_not_change_slots(self):
        m, l = deepcopy(self.m), deepcopy(self.ledger)
        index = self.build()
        data = view.encode(index)
        self.assertEqual(index, view.parse(data))
        self.assertEqual(data, view.encode(self.build()))
        self.assertNotIn(b"NEVER_COPY", data)
        a, b, c, d, e = index["groups"]
        self.assertEqual(a["last_yield"], STAMP)
        self.assertEqual((b["served"], b["inflight"], b["title"], b["evidence"]), (0, 1, "第二题", NOTE))
        self.assertEqual(c["reason"], "wait")
        self.assertEqual(d["available"], False)
        self.assertEqual(e["next"], "Check U")
        report = view.check_inventory(index, self.rows)
        self.assertEqual(report["scores"], {0: 1, 1: 2})
        self.assertEqual(report["minimum"], ["E"])
        self.assertEqual(report["research_candidates"], 7)
        self.assertEqual(report["max_children"], 6)
        self.assertEqual(report["recent_author_notes"], 1)
        self.assertEqual(report["unmatched"], [])
        self.assertIs(index["execution_authorized"], False)
        self.assertIs(report["execution_authorized"], False)
        self.assertEqual((self.m, self.ledger), (m, l))

    def test_digest_is_over_complete_bytes(self):
        a, b = blob(self.m), blob(self.ledger)
        one = view.build(a, b)
        two = view.build(a+b" ", b+b"\n")
        for name, raw in (("map_sha256", a), ("ledger_sha256", b)):
            self.assertEqual(one[name], sha256(raw).hexdigest())
            self.assertNotEqual(one[name], two[name])

    def test_check_inventory_requires_unique_exact_publications_and_kinds(self):
        index = self.build()
        with self.assertRaisesRegex(ValueError, "duplicate"):
            view.check_inventory(index, self.rows * 2)
        self.rows[0]["publication_id"] = "TP2-NEW"
        self.rows[-1]["kind"] = "GOVERNANCE"
        self.rows.extend([task("missing"), task("old", state="COMPLETE")])
        report = view.check_inventory(index, self.rows)
        self.assertEqual(report["unmatched"], [["T0", "TP2-NEW"], ["T8", "TP2-T8"], ["missing", "TP2-missing"]])
        self.assertEqual(report["research_candidates"], 6)

    def test_reject_bad_control_inputs(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            view.parse(b'{"key":1,"key":3}')
        for k, mutation in enumerate((
            lambda m,l: m["groups"].append(m["groups"][0]),
            lambda m,l: m["groups"][0].update(group_kind="UNLISTED"),
            lambda m,l: m["groups"][1]["research_update"].update(service_credit=True),
            lambda m,l: m["groups"][1]["research_update"].update(source=NOTE.replace("blob/", "tree/")),
            lambda m,l: m["groups"][1].update(evidence=[]),
            lambda m,l: m["groups"][2].update(recheck_after=None),
            lambda m,l: m["groups"][2].update(available_for_budget=1),
            lambda m,l: m["groups"][4]["portable_frontier"].update(native_claim_or_result_granted=True),
            lambda m,l: m["task_assignments"]["T0"].update(mother_problem_id="X"),
            lambda m,l: m["task_assignments"]["T0"].update(publication_id="TP2-OTHER"),
            lambda m,l: m.update(as_of="2026-12-01"),
            lambda m,l: l.update(execution_authorized=True),
            lambda m,l: l.update(quantum_seconds=150),
            lambda m,l: l["groups"]["A"].update(served_slots=3),
            lambda m,l: l["groups"]["B"].update(inflight_slots=0),
            lambda m,l: l["active_run_by_worker"].clear(),
            lambda m,l: l["runs"]["RUN-A"].update(ended_at="2026-01-01"),
            lambda m,l: l["runs"]["RUN-B"].update(run_id="RUN-A"),
            lambda m,l: l["runs"]["RUN-C"].update(state="UNKNOWN"),
        )):
            m, l = deepcopy(self.m), deepcopy(self.ledger)
            with self.subTest(k=k), self.assertRaises(ValueError):
                mutation(m, l)
                view.build(blob(m), blob(l))

    def test_historical_noncurrent_groups_do_not_get_a_vote(self):
        self.m["groups"][4]["status"] = "CLOSED"
        self.m["groups"][0]["status"] = "CLOSED"
        self.m["groups"][1]["status"] = "CLOSED"
        report = view.check_inventory(self.build(), self.rows)
        self.assertEqual(report["minimum"], [])
        self.assertEqual(report["eligible"], 0)
        self.assertEqual(report["scores"], {})
