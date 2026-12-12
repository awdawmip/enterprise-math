"""Finite census on pinned files. Actor, claim and policy checks use native.py."""
from collections import Counter, defaultdict

from store import RR, DR, sha, digest


def exclusions(db, results, reviews):
    excluded = {}
    causes = defaultdict(list)

    def rr(row, why):
        rid = row["result_id"]
        assert rid not in excluded and results[rid][0] == row["record_path"]
        db.pin(row["record_path"], row["record_blob_sha1"])
        assert row.get("operational") is not True
        excluded[rid] = why

    def dr(row, why):
        did = row["review_id"]
        path, data = reviews[did]
        assert row["review_record_path"] == path and row["result_id"] == data["result_id"]
        db.pin(path, row["review_record_blob_sha1"])
        assert why not in causes[did]
        causes[did].append(why)

    one, = db.obj("research_result_record_quarantines.json")["entries"]
    rr(one, "record")
    assert one["corrected_result_id"] in results
    for row in db.obj("research_result_authority_quarantines.json")["entries"]:
        rr(row, "result_authority")
        for pin in row["dependency_pins"]:
            db.pin(pin["path"], pin["git_blob_sha1"], pin.get("sha256"))
        parent = row["result_id"]
        derived = row["derived_reviews"]
        assert sorted(y["review_id"] for y in derived) == sorted(
            i for i, (_, d) in reviews.items() if d["result_id"] == parent)
        for child in derived:
            dr(child, "derived")
    for file, why in (
        ("research_result_review_audit_quarantines.json", "audit"),
        ("research_result_review_binding_quarantines.json", "binding"),
        ("research_driver_review_authority_quarantines.json", "driver"),
        ("control_plane/driver_review_authority_quarantine_addendum_20260904.json", "addendum"),
    ):
        for row in db.obj(file)["entries"]:
            dr(row, why)
    assert len(causes) == 55
    counts = Counter(reason for values in causes.values() for reason in values)
    assert counts == dict(derived=12, audit=26, binding=1, driver=19, addendum=5)
    replacements = db.groups("research_result_control_replacements", "replacement_id")
    (path, edge), = replacements.values()
    assert edge["replacement_id"] == "RCR-A6472AFFA23A84B62942"
    source, target = edge["historical_result_id"], edge["corrected_result_id"]
    for key, ident in (("historical", source), ("corrected", target)):
        assert results[ident][0] == edge[key + "_record_path"]
        db.pin(results[ident][0], edge[key + "_record_blob_sha1"])
    assert edge["operational_result_id"] == target and edge["history_preserved"]
    # The corrected record itself is separately withheld. Neither can enter.
    assert source not in excluded and excluded[target] == "result_authority"
    excluded[source] = "replaced"
    for i, (_, d) in reviews.items():
        kind = excluded.get(d["result_id"])
        if kind in {"replaced", "record"}:
            causes[i].append(kind)
    assert len(excluded) == 15 and len(causes) == 57
    return excluded, dict(causes), db.bound(path)


def receipt(db, cutover, pair, kind):
    path, row = pair
    pin = cutover.get(path)
    if pin is not None:
        db.pin(path, pin["git_blob_sha1"], pin["sha256"])
        return "cutover"
    obj = row["write_authorization"]
    assert obj["kind"] == kind
    assert obj["schema"] == "ENTERPRISE_MATH_CONTROL_WRITE_AUTHORIZATION_V1"
    assert obj["payload_sha256"] == digest({
        k: v for k, v in row.items() if not k.startswith("_") and k != "write_authorization"
    }), path
    return "bound_receipt"


def normalized(db, raw, kind):
    result = kind == "result"
    contents = db.obj("research_result_record_compatibility.json")[kind + "_normalizations"]
    corrections = {}
    out = {i: dict(row) for i, (_, row) in raw.items()}
    for spec in contents:
        ident = spec[kind + "_id"]
        path, orig = raw[ident]
        assert path == spec["record_path"] and ident not in corrections
        db.pin(path, spec["record_blob_sha1"])
        corrections[ident] = spec["normalization_id"]
        for change in spec["field_aliases"]:
            assert orig.get(change["field"]) == change["from"]
            out[ident][change["field"]] = change["to"]
        key = "return" if result else "review"
        manifest = [dict(x) for x in orig.get("output_manifest", []) if isinstance(x, dict)]
        row = out[ident]
        if "return_artifact_from_manifest" in spec:
            target = spec["return_artifact_from_manifest"]
            (item,) = [x for x in manifest if x.get("path") == target]
            assert not orig.get("return_path") and not orig.get("return_blob_sha1")
            db.pin(target, item["git_blob_sha1"])
            row.update(return_path=target, return_blob_sha1=item["git_blob_sha1"])
        for artifact in spec["artifact_sha256_repairs"]:
            children = [x for x in manifest if x.get("path") == artifact]
            primary = artifact == row[key + "_path"]
            assert primary or len(children) == 1
            value = "sha256:" + sha(db.read(artifact))
            if primary:
                db.pin(artifact, row[key + "_blob_sha1"])
                row[key + "_sha256"] = value
            for item in children:
                db.pin(artifact, item["git_blob_sha1"])
                item["sha256"] = value
        if manifest:
            row["output_manifest"] = manifest
    return out, corrections


def current(db, raw_r, raw_v, excluded, causes):
    rr, rc = normalized(db, raw_r, "result")
    dr, dc = normalized(db, raw_v, "review")
    assert len(rc) == 60 and len(dc) == 2
    rr = {k: v for k, v in rr.items() if k not in excluded}
    dr = {k: v for k, v in dr.items() if k not in causes}
    assert len(rr) == 192 and len(dr) == 159
    by = defaultdict(list)
    cuts = db.obj("control_plane/continuation_record_cutover.json")["records"]
    count_r, count_v = Counter(), Counter()
    no_secondary = []
    for ident, r in rr.items():
        count_r[receipt(db, cuts, raw_r[ident], "RESULT")] += 1
        db.pin(r["return_path"], r["return_blob_sha1"], r.get("return_sha256"))
        if not r.get("return_sha256"):
            no_secondary.append(ident)
    assert no_secondary == ["RR-7FED4A83F3922D37319D"]
    for ident, d in dr.items():
        count_v[receipt(db, cuts, raw_v[ident], "REVIEW")] += 1
        rid = d["result_id"]
        r = rr[rid]
        assert all(d.get(k) == r.get(k) for k in ("task_id", "publication_id", "execution_record_id")), ident
        path = raw_r[rid][0]
        assert path == d["result_record_path"]
        db.pin(path, d.get("result_record_blob_sha1", db.tree[path]), d["result_record_sha256"])
        db.pin(d["review_path"], d["review_blob_sha1"], d["review_sha256"])
        assert not any(d.get(key) for key in ("working_truth_granted", "canonical_promotion_granted",
                                             "foundation_authority_granted"))
        by[rid].append(ident)
    assert not set(no_secondary).intersection(by)
    assert count_r == dict(cutover=169, bound_receipt=23)
    assert count_v == dict(cutover=126, bound_receipt=33)
    stats = {"results": count_r, "reviews": count_v, "return_without_secondary": no_secondary,
             "visible_reviews": Counter(d["disposition"] for d in dr.values())}
    return rr, dr, by, stats


def resolve(db, rr, dr, by):
    intake = db.groups("research_review_intakes", "intake_id")
    passes = db.groups("research_review_reference_passes", "pass_id")
    synth = db.groups("research_review_syntheses", "synthesis_id")
    assert (len(intake), len(passes), len(synth)) == (5, 35, 5)
    decisions = {}
    intake_ids = set()
    pass_ids = set()
    for sid, (file, row) in synth.items():
        rid = row["result_id"]
        iid = row["intake_id"]
        assert rid not in decisions and iid not in intake_ids
        intake_ids.add(iid)
        ipath, packet = intake[iid]
        assert file.split("/")[1] == ipath.split("/")[1] == rid
        refs = [(pid, p, x) for pid, (p, x) in passes.items() if x["intake_id"] == iid]
        assert refs and sorted(x["pass_number"] for _, _, x in refs) == list(range(1, len(refs) + 1))
        for pid, p, _ in refs:
            assert p.split("/")[1] == iid
            pass_ids.add(pid)
        ids = sorted(by[rid])
        for obj in [row, packet, *(x for _, _, x in refs)]:
            assert obj["result_id"] == rid and obj["intake_id"] == iid
            assert sorted(obj["review_ids"]) == ids
            assert obj["review_set_sha256"] == "sha256:" + digest(ids)
            assert not obj["working_truth_granted"] and not obj["canonical_promotion_granted"]
        assert all(o["all_reviews_retained"] and not o["latest_review_wins"] for o in (packet, row))
        decisions[rid] = dict(authority=sid, disposition=row["operational_disposition"],
                              intake=iid, passes=sorted(pid for pid, _, _ in refs),
                              state="REVIEW_SYNTHESIS_" + ("TERMINAL" if row["terminal"] else "NONTERMINAL"))
    assert intake_ids == set(intake) and pass_ids == set(passes)
    for rid in rr:
        ids = sorted(by[rid])
        if rid not in decisions:
            if len(ids) == 1:
                item = dict(state="SINGLE_REVIEW_FLOW", authority=ids[0], disposition=dr[ids[0]]["disposition"])
            else:
                item = dict(state="AWAITING_REVIEW_INTAKE" if ids else "NO_REVIEW",
                            authority=None, disposition=None)
            decisions[rid] = item
        decisions[rid]["reviews"] = ids
    states = Counter(y["state"] for y in decisions.values())
    assert states == dict(SINGLE_REVIEW_FLOW=146, NO_REVIEW=39, REVIEW_SYNTHESIS_TERMINAL=3,
                          REVIEW_SYNTHESIS_NONTERMINAL=2, AWAITING_REVIEW_INTAKE=2)
    accepted = {i for i, y in decisions.items() if y["disposition"] == "ACCEPTED"}
    assert len(accepted) == 139
    return decisions


def reduce(db):
    results = db.groups(RR, "result_id")
    reviews = db.groups(DR, "review_id")
    assert len(results) == 207 and len(reviews) == 216
    excluded, causes, edge = exclusions(db, results, reviews)
    rr, dr, by, stats = current(db, results, reviews, excluded, causes)
    decisions = resolve(db, rr, dr, by)
    return dict(excluded_results=excluded, excluded_reviews=causes, replacement=edge,
                counts=stats, decisions=decisions), rr, dr
