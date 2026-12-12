"""Recompute the 12-selector inspection. Run from a full public Git clone."""
from argparse import ArgumentParser
from collections import Counter
import json

from store import SOURCE, START, RR, DR, Frozen, changes, tree_heads, digest
from reduce import reduce
from history import integrated
from atlas import routing, history_and_support
from typescan import survey


def run(extended=False):
    with Frozen() as db:
        raw_results = db.groups(RR, "result_id")
        raw_reviews = db.groups(DR, "review_id")
        census, rr, dr = reduce(db)
        report = survey(db, raw_results, raw_reviews, census)
        rows = report.pop("records")
        effective = census["decisions"]
        by_id = {j: i for i, row in effective.items() for j in row["reviews"]}
        assert set(by_id) == set(dr)
        used = set(raw_reviews) - set(census["excluded_reviews"])
        assert used == set(by_id) and len(used) == 159
        graph = history_and_support(db, raw_results, raw_reviews, census)
        heads = routing(db, raw_results)
        args = dict(
            scope="PORTABLE AUTHOR AUDIT ONLY",
            source=SOURCE, baseline=START, trees=tree_heads(), history=integrated(db),
            removed=changes(db)["withdrawn_only"],
            current=dict(results=len(raw_results), reviews=len(raw_reviews),
                         eligible_results=len(rr), eligible_reviews=len(dr),
                         receipt_counts=census["counts"],
                         states=Counter(r["state"] for r in effective.values()),
                         authorities=sum(r["authority"] is not None for r in effective.values()),
                         rulings=Counter(r["disposition"] for r in effective.values() if r["authority"]),
                         authority_digest=digest(effective), historical_map_digest=digest(rows),
                         exclusions_by_trigger=Counter(t for ts in census["excluded_reviews"].values() for t in ts)),
            scope_scan=report, lineage=heads, atlas=graph,
            bound_paths_at_source=len(db.pins), source_pin_set_digest=digest(db.pins))
        if extended:
            args.update(census=census, records=rows, bound_files=db.pins)
        else:
            keys = {}
            compact = {}
            for did, row in sorted(rows.items()):
                rec = {k: v for k, v in row.items() if k not in
                       ("type_test", "review", "raw_result", "record", "task")}
                if "type_test" in row:
                    desc = row["type_test"]
                    keys.setdefault(digest(desc), (len(keys), desc))
                    rec["test"] = keys[digest(desc)][0]
                compact[did] = rec
            args.update(type_tests=dict(keys.values()), reviews=compact)
        return args


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    cli = ArgumentParser()
    cli.add_argument("--full", action="store_true", help="include every path and each intermediate ruling")
    print(json.dumps(run(cli.parse_args().full), indent=2, ensure_ascii=False, sort_keys=True))
