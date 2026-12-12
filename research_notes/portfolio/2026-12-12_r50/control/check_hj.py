"""Read the two public HJ chains at the historical repair commit. No network or writes."""
from hashlib import sha256, sha1
import json

from check_source import git, require

REF = "143a0fe1d12f75ccef8c3a4fd25a94ae5af69c57"
PARENT = "41423fa71e8363d49a95576783231840efbd24ae"
NEW = "research_driver_followups/DR-289F116DBE89C6FA1339/DFU-5303440ADDFCF2779C1F.json"
INTENT = ("driver_reviews/mcp/MCP-3c73e0485fb44f0282316e8b698c27f1/"
          "d535bc6c9785403c3cb2/R50_HJ_CONTINUATION.json")
PINS = (
    ("research_result_records/RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-INDEPENDENT-REPLICATION/RR-680C6257EEF10F6F1C16.json",
     "2260864263ff531575f91e8a0cb01454d74c1bb0f7989ed7b9d1015dbdd260e5"),
    ("research_returns/NATIVE_FILAMENT_POSTAUDIT_HYPERBOLA_JOUKOWSKI_INDEPENDENT_REPLICATION_RETURN_20260829.md",
     "1e40bfe1b3b24a604f703233887200b30a2816acc56a38f63711e4b3bf640d3e"),
    ("research_result_reviews/RR-680C6257EEF10F6F1C16/DR-289F116DBE89C6FA1339.json",
     "81c5c54aa8d6f9ca78382cd773ddb79b203a38751b60fa7d13e36c14aee06173"),
    ("driver_reviews/NATIVE_FILAMENT_POSTAUDIT_HYPERBOLA_JOUKOWSKI_INDEPENDENT_REPLICATION_DRIVER_REVIEW_20260829.md",
     "5f08f144d6b4729d661556062411698739b1e4d077519db0dcae6f7e6728e6d5"),
    ("research_result_records/RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-EXTERNAL-PRIOR-ART-AUDIT/RR-2280B8F2EFAAD8463C92.json",
     "a1d384583af8f33b1da53929d94295f501aa5cfd26daeee4e613640d0243966c"),
    ("research_artifacts/mcp/RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-EXTERNAL-PRIOR-ART-AUDIT/MCP-32afd25714bd46df90008c60ad1681e1/360ef5ed3b852a0010c7/FULL_PRIOR_ART_RETURN_20261011.md",
     "e77ec32da7a8bff86ef9384e7250e2e905b19b29764269355882c65f26479288"),
    ("research_result_reviews/RR-2280B8F2EFAAD8463C92/DR-7EAFB91608E439734348.json",
     "f7e1cf1f66da385bd37febffc56f794770f9d30b0af9604868c74db37b51ea6f"),
    ("driver_reviews/mcp/MCP-d039121849834a0c9a42660e4d8ccc4f/3e265e3d3683e5b708e6/OWNER_SIX_ROW_FORMAL_REVIEW_20261011.md",
     "f5aa119446a90d7e899559cbc5418c7025f5691e5e5f5b43e2d7b88aaba05046"),
    ("research_driver_followups/DR-289F116DBE89C6FA1339/DFU-2D40311F1784F024C5CA.json",
     "b69f1c4c93d0110691489b6707e7453b386a5413877f8bc0dd99eb72a9c99938"),
    ("research_driver_followups/DR-7EAFB91608E439734348/DFU-0CB4D9BD4663AED702CF.json",
     "223884bd8ce4771e777a8f621142d82f9d14e81e8ec1459752f0803b83e4f83e"),
    ("research_task_records/RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-EXTERNAL-PRIOR-ART-AUDIT/TP2-0B9541A191FE5231A19B.json",
     "65033978a45484976c862421f5675eb6e7df5a40fab762be909f4dff996d6933"),
    ("research_task_records/RS-NATIVE-FILAMENT-POSTAUDIT-HYPERBOLA-JOUKOWSKI-EXTERNAL-PRIOR-ART-AUDIT/TP2-39ACFC69F85D8661CFBF.json",
     "04845c3c90a08d97562f39f50caab8caa2158afaf40e9ea498adbf8817fea27f"),
)


def raw(path):
    return git("show", REF + ":" + path)


def blob(data):
    return "sha1:" + sha1(b"blob %d\0" % len(data) + data).hexdigest()


def match(path, checksum, blob_id):
    data = raw(path)
    require(checksum == "sha256:" + sha256(data).hexdigest() and blob_id == blob(data), path)


def main():
    require(git("rev-parse", REF + "^").decode().strip() == PARENT, "parent")
    require(git("diff", "--name-status", PARENT, REF).decode().splitlines() == ["A\t" + NEW], "delta")
    for path, checksum in PINS:
        require(sha256(raw(path)).hexdigest() == checksum, path)
    rec = {i: json.loads(raw(PINS[i][0])) for i in (0, 2, 4, 6, 8, 9, 10, 11)}
    for j, dest in [(0, "FOLLOWUP_TASK"), (4, "ARCHIVE")]:
        res, review, packet = rec[j], rec[j + 2], rec[8 + j // 4]
        require(review["disposition"] == "ACCEPTED" and review["destination_class"] == dest, dest)
        require(review["result_record_sha256"] == "sha256:" + PINS[j][1], "result")
        for field in ("result_id", "task_id", "publication_id", "execution_record_id"):
            require(res[field] == review[field], field)
        require(review["review_id"] == packet["review_id"], "original follow-up")
        require(res["taskbook_blob_sha1"] == blob(raw(res["taskbook_path"])), "taskbook")
        for item in res["output_manifest"]:
            match(item["path"], item["sha256"], item["git_blob_sha1"])
        match(review["review_path"], review["review_sha256"], review["review_blob_sha1"])
        reviews = git("ls-tree", "-r", "--name-only", REF, "--",
                      "research_result_reviews/" + res["result_id"]).decode().splitlines()
        require(reviews == [PINS[j + 2][0]], "review set")
        print(res["result_id"], review["review_id"], dest, len(res["output_manifest"]), "outputs")

    a, b = rec[11], rec[10]
    require(a["publication_id"] == b["supersedes_publication_id"] and
            b["publication_generation"] == 2, "lineage")
    require(rec[2]["destination_ref_or_none"] == a["task_id"] + "/" + a["publication_id"] and
            rec[6]["publication_id"] == b["publication_id"], "destination")
    for item in (a, b):
        require(item["taskbook_blob_sha1"] == blob(raw(item["taskbook_path"])), "book")
    for field in ("task_id", "owner", "parent_objective_id", "frontier", "terminal_scope",
                  "next_action", "task_lineage", "parent_task_id", "kind"):
        require(a[field] == b[field], field)

    require(sha256(raw(NEW)).hexdigest() ==
            "54733a7bd32d093be60b29395835ff7a4b7978ac17f1080a89a58f3c59d77143", "new bytes")
    new, spec = json.loads(raw(NEW)), json.loads(raw(INTENT))
    for field in ("decision", "existing_task_publications", "current_destination_continuation"):
        require(new[field] == spec[field], field)
    require(spec["gate_decisions"] == [x for x in new["gate_decisions"]
                                       if x["decision"] != "NOT_REVIEWED"], "gates")
    require(new["decision"] == "EXISTING_PUBLISHED_TASK_BOUND" and
            new["current_destination_continuation"]["publication_id"] == b["publication_id"],
            "continuation")
    require(len(new["existing_task_publications"]) == 1 and
            new["existing_task_publications"][0]["publication_id"] == a["publication_id"],
            "named publication")
    require([x["record_sha256"] for x in new["existing_task_pins"]] ==
            ["sha256:" + PINS[i][1] for i in (11, 10)], "pins")
    old = new["supersedes_followup_packet"]
    require(old["packet_id"] == rec[8]["packet_id"] == spec["supersedes_followup_packet_id"] and
            old["record_sha256"] == "sha256:" + PINS[8][1], "original")
    who = new["materialization_publisher"]
    require(who["driver_id"] == "EM-DVR-3EFD0A" and
            who["source_review_driver_id"] == new["driver_id"] == "EM-DVR-P8H4Q2", "credit")
    require(who["source_review_authority_id"] == new["review_id"] == rec[2]["review_id"], "review")
    require(who["authority_record_sha256"] ==
            "sha256:" + sha256(raw(who["authority_record_path"])).hexdigest(), "authority")
    require(not new["task_publications"] and all(v is False for k, v in new.items()
                                                 if k.endswith("_granted")), "no new grant")
    print(new["packet_id"], new["decision"], "public records verified")


if __name__ == "__main__":
    main()
