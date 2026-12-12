"""Separate the combinatorial atlas from admissibility of each proposed input."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from store import START, MIDDLE, SOURCE, DR, RR, digest, sha


BASE = "research_artifacts/GEO6_OBJECTIVE_SEMANTIC_SELECTOR_SYNTHESIS/"
GEO = "RS-GEO6-OBJECTIVE-SEMANTIC-SELECTOR-SYNTHESIS"
L1 = "RS-P000-L1-NATIVE-CARRIER-CONTACT-BRIDGE"
OBJ = "OBJ-EXTERNAL-GEOMETRY-STRUCTURAL-TRANSFER-20260830"
GEN3 = "TP2-AA14FBBC7B234E6DCD4A"
GEN21 = "TP2-FBDBDBE1C5BDF65F97A0"
MANDATORY = "DR-61B4E8C29A705FD31746"
REPLACED = "DR-6D2A91F4C8E3057B1246"


def routing(db, results):
    head_path = f"research_objective_heads/{OBJ}.json"
    head = db.obj(head_path)
    oid = head["objective_generation_id"]
    assert oid == "OG-BB398D541DDECF58D19E" and head["objective_status"] == "OPEN"
    c_id = "OG-7A3E19C4D8B2056F1A92"
    prefix = f"research_objective_head_events/{OBJ}/"
    assert [p for p in db.tree if p.startswith(prefix)] == [prefix + oid + ".json"]
    event = db.obj(prefix + oid + ".json")
    opened = f"research_objective_records/{OBJ}/{oid}.json"
    for row in (head, event, db.obj(opened)):
        for key in ("objective_id", "objective_generation_id", "generation", "objective_status"):
            assert row[key] == head[key]
    assert event["objective_record_sha256"] == head["objective_record_sha256"] == "sha256:" + sha(db.read(opened))
    retained = f"research_objective_records/{OBJ}/{c_id}.json"
    old = db.obj(retained)
    assert old["previous_objective_generation_id"] == oid and old["objective_status"] == "CLOSED"
    assert old["generation"] == 2 and old["terminal_selector_state"]["partially_constrained_by_accepted_datum"] == 9
    # Check the explicit selector, its intake, two passes and synthesis; never
    # elect a publication by timestamp or by its generation number.
    resolution = "research_task_publication_resolutions.json"
    relevant = [x for x in db.obj(resolution)["resolutions"] if x["task_id"] in (GEO, L1)]
    (rule,) = relevant
    assert rule["task_id"] == L1 and rule["operational_publication_id"] == GEN21
    packet = f"research_parallel_intakes/{L1}/{rule['parallel_intake_id']}.json"
    synthesis = f"research_parallel_syntheses/{L1}/{rule['parallel_synthesis_id']}.json"
    decision = db.obj(synthesis)
    assert decision["operational_publication_id"] == GEN21
    assert len(decision["reference_pass_ids"]) == 2 and not decision["task_terminal"]
    refs = [f"research_parallel_reference_passes/{decision['intake_id']}/{pid}.json"
            for pid in decision["reference_pass_ids"]]
    for p in [packet, synthesis] + refs:
        row = db.obj(p)
        assert row["evidence_set_sha256"] == rule["evidence_set_sha256"]
        assert sorted(row["publication_ids"]) == sorted(rule["retained_parallel_publication_ids"])
        assert row["task_id"] == L1 and row["intake_id"] == rule["parallel_intake_id"]
    tasks = {}
    for name, pub, gen in [(GEO, GEN3, 3), (L1, GEN21, 21)]:
        folder = f"research_task_records/{name}/"
        entries = {Path(p).stem: db.obj(p) for p in db.tree if p.startswith(folder)}
        if name == GEO:
            assert set(entries) - {r["supersedes_publication_id"] for r in entries.values()} == {pub}
            assert entries[pub]["parent_objective_generation_id"] == oid
            assert MANDATORY in entries[pub]["dependencies"]
        detail = entries[pub]
        assert detail["publication_generation"] == gen and detail["record_state"] == "ACTIVE"
        assert detail["effective_priority"] == "P0" and detail["claimable"] is True
        db.pin(detail["taskbook_path"], detail["taskbook_blob_sha1"])
        assert not any(r["publication_id"] == pub for _, r in results.values())
        tasks[name] = dict(publication=pub, generation=gen, record=db.bound(folder + pub + ".json"),
                           taskbook=db.bound(detail["taskbook_path"]), results_on_publication=0)
    return dict(objective_id=OBJ, head=oid, state="OPEN", selected=db.bound(head_path),
                retained_closed_generation=db.bound(retained), tasks=tasks,
                l1_composition=[db.bound(p) for p in [resolution, packet, *refs, synthesis]])


def combinatorics(atlas, frozen):
    names = [r["id"] for r in atlas["selectors"]]
    assert len(set(names)) == len(names) == 12
    matrix = atlas["pair_matrix"]
    assert names == frozen["selectors"] == matrix["order"]
    pairs = {}
    assert matrix["upper_rows"] == frozen["upper_rows"] and len(matrix["upper_rows"]) == 11
    for i, row in enumerate(matrix["upper_rows"]):
        assert len(row) == 11 - i
        for j, value in enumerate(row, i + 1):
            pairs[i, j] = value
    assert set(pairs) == set(combinations(range(12), 2))
    assert Counter(pairs.values()) == dict(D=9, X=4, O=53)
    edges = {tuple(e) for e in atlas["dependency_dag"]}
    assert len(edges) == 7 and all(0 <= i < j < 12 for i, j in edges)

    def reach(dag):
        result = set(dag)
        for m in range(12):
            result |= {(a, b) for a, c in result for d, b in result if c == m == d}
        return result

    assert reach(edges) == {e for e, k in pairs.items() if k == "D"}
    assert all(e not in reach(edges - {e}) for e in edges)
    assert atlas["dependency_dag"] == frozen["dependency_dag"]
    roots = sorted(set(range(12)) - {j for _, j in edges})
    assert roots == atlas["roots"] == frozen["roots"] == [0, 1, 2, 3, 4, 8]
    assert len(atlas["recommendations"]) == frozen["recommendation_count"] == 3
    return dict(selectors=names, contracts=[r["contract"] for r in atlas["selectors"]],
                pair_counts=Counter(pairs.values()), rows=matrix["upper_rows"],
                roots=roots, cover=sorted(edges), implied=sorted(reach(edges) - edges),
                recommendations=atlas["recommendations"])


def history_and_support(db, results, reviews, summary):
    past = db.obj(BASE + "selector_atlas.json")
    atlas = db.obj(BASE + "selector_atlas_v2.json")
    table = db.obj(BASE + "accepted_resolver_manifest_v2.json")
    only, = [p for p in db.tree if p.endswith("/geo6_gen3_accepted_frontier_rebase_20261116.json")]
    rebased = db.obj(only)
    assert past["snapshot"] == atlas["base_snapshot"] == START
    assert table["execution_snapshot"] == atlas["execution_snapshot"] == MIDDLE
    assert all(past[k] == atlas[k] for k in
               ("selectors", "dependency_dag", "pair_matrix", "roots", "counts", "recommendations"))
    graph = combinatorics(atlas, rebased["frozen_math"])
    assert not table["full_resolvers"] and not rebased["frozen_math"]["full_resolvers"]
    assert atlas["counts"] == dict(R=0, P=3, U=9, D=0)
    assert [r["partial_indices"] for r in rebased["stages"]] == [
        [0, 2, 7], [0, 2, 6, 7, 11], [0, 2, 3, 4, 5, 6, 7, 8, 11]]
    for stage in rebased["stages"]:
        k = len(stage["partial_indices"])
        assert stage["counts"] == dict(R=0, P=k, U=12-k, D=0)
    decisions = summary["decisions"]
    causes = summary["excluded_reviews"]
    lanes = {}
    for key, (topic, rid, did) in atlas["lane_legend"].items():
        current = decisions[rid]
        assert current["disposition"] == "ACCEPTED" and did in current["reviews"]
        lanes[key] = dict(result=rid, authority=current["authority"], reviews=current["reviews"])
    assert len(lanes) == 3
    # These are retrospective pair tests. None revives the old V2 manifest.
    continuity = {}
    support = {}
    original = {}
    lost = []
    for rid, did, tag, disposition, mapping in table["candidates"]:
        assert did not in continuity and reviews[did][1]["result_id"] == rid
        assert disposition == reviews[did][1]["disposition"] == "ACCEPTED"
        current = decisions[rid]
        ok = did in current["reviews"] and current["disposition"] == "ACCEPTED"
        if not ok:
            assert causes[did] == ["audit"] and current["state"] == "NO_REVIEW"
            lost.append(did[:9])
        continuity[did] = dict(result=rid, tag=tag, impact=mapping,
                               effective_authority=current["authority"] if ok else None)
        for index, typ in mapping:
            if typ == "P":
                original.setdefault(str(index), []).append(rid)
                if ok:
                    support.setdefault(str(index), []).append(rid)
    assert len(continuity) == 11 and sorted(lost) == ["DR-1E9A6C", "DR-61B4E8", "DR-7F2A91"]
    assert {k: sorted(v) for k, v in original.items()} == {
        k: sorted(v) for k, v in table["partial_bindings"].items()}
    assert all(sorted(original.get(str(i), [])) == sorted(row["resolvers"])
               for i, row in enumerate(atlas["selectors"]))
    assert set(support) == {"2", "7"} and [len(support[i]) for i in ("2", "7")] == [2, 1]
    gen1 = db.obj(BASE + "accepted_resolver_manifest.json")
    assert REPLACED in {r[1] for r in gen1["candidates"]}
    assert REPLACED not in reviews and MANDATORY in continuity
    target = "RR-985AEE277DE45AFCC9D8"
    assert set(did for did, (_, d) in reviews.items() if d["result_id"] == target) == {
        MANDATORY, "DR-6B1E9A4C2D705F831472"}
    withheld = {MANDATORY, "DR-6B1E9A4C2D705F831472", "DR-1E9A6C4B2F7D3058A4C1",
                "DR-7F2A91C5D4B306E82194"}
    for step in rebased["stages"][:2]:
        rid, did = step["evidence"].split(" / ")
        assert reviews[did][1]["result_id"] == rid
        withheld.add(did)
    for row in rebased["terminal_review_bindings"]:
        did = row["review_id"]
        assert reviews[did][1]["result_id"] == row["result_id"]
        withheld.add(did)
    audit = {}
    for item in db.obj("research_result_review_audit_quarantines.json")["entries"]:
        did = item["review_id"]
        if did not in withheld:
            continue
        assert item["history_preserved"] and not item["operational"]
        assert "audit" in causes[did]
        review = reviews[did][1]
        rid = review["result_id"]
        result_hidden = rid in summary["excluded_results"]
        if result_hidden:
            assert "derived" in causes[did] and rid not in decisions
        else:
            assert decisions[rid]["state"] == "NO_REVIEW"
        path = results[rid][0]
        assert item["result_record_path"] == path
        db.pin(path, item["result_record_blob_sha1"])
        reasons = item["allowed_review_audit_errors"]
        assert set(reasons) >= {"result record digest drift", "review artifact digest drift"}
        binding = {}
        for key, path in [("result_record", path), ("review", review["review_path"])]:
            expected = review.get(key + "_sha256")
            actual = sha(db.read(path))
            assert expected != "sha256:" + actual
            binding[key] = dict(path=path, captured_sha256=expected or None, current_sha256=actual)
        audit[did] = dict(result=rid, bindings=binding, reasons=reasons, result_hidden=result_hidden)
    assert len(audit) == len(withheld) == 9
    assert sum(row["result_hidden"] for row in audit.values()) == 3
    assert sum(b["captured_sha256"] is None for row in audit.values() for b in row["bindings"].values()) == 16
    return dict(graph=graph, historical_stages=rebased["stages"], lane_authority=lanes,
                historical_pair_tests=continuity, surviving_v2_partial_bindings=support,
                audit_blockers=audit, required_review_is_operational=False)
