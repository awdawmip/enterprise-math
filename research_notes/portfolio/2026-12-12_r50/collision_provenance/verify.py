"""Offline bibliographic ledger checks. Optional files are read as bytes only."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parent


def require(test, msg):
    if not test:
        raise ValueError(msg)


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def check_queries(book):
    dois, arxiv = [], []
    retries = 0
    for row in book["crossref"]:
        fields = parse_qs(urlsplit(row["url"]).query)
        require(fields.get("query.title", fields.get("query.bibliographic")) ==
                [row["query"]], row["id"])
        require(row["http"] in ([200], [429, 200]), row["id"])
        retries += len(row["http"]) - 1
        require(len(row["doi"]) == int(fields["rows"][0]), row["id"])
        dois.extend(x.lower() for x in row["doi"])
    for row in book["arxiv"]:
        fields = parse_qs(urlsplit(row["url"]).query)
        require(fields["search_query"] == [row["query"]], row["id"])
        start = int(fields.get("start", [0])[0])
        limit = int(fields["max_results"][0])
        require(len(row["items"]) == min(limit, row["total"] - start), row["id"])
        arxiv.extend(row["items"])
    for key in ["10.1017/s0004972709000744", "10.1017/s1446788700026367",
                "10.1090/s0025-5718-03-01617-x", "10.1090/s0025-5718-05-01760-6"]:
        require(key in dois, key)
    for key in ["2505.00433v2", "quant-ph/0208183v1", "1312.1485v3", "1109.0024v3"]:
        require(key in arxiv, key)
    return {"arxiv_queries": len({r["query"] for r in book["arxiv"]}),
            "arxiv_pages": len(book["arxiv"]), "arxiv_codes": len(set(arxiv)),
            "crossref_pages": len(book["crossref"]), "retries": retries,
            "crossref_distinct_queries": len({r["query"] for r in book["crossref"]}),
            "doi_records": len(dois), "distinct_doi": len(set(dois)),
            "openalex_throttled": len(book["openalex_http_429"])}


def check_history(history, archive):
    rows, comp = history["commits"], history["comparison"]
    commits = {row["commit"] for row in rows}
    blobs = {row["blob"] for row in rows}
    require(len(commits) == len(rows) == comp["ahead_by"] + 1, "commit count")
    require(rows[0]["commit"] == comp["base"] == comp["merge_base"] and
            rows[-1]["commit"] == comp["head"] and comp["behind_by"] == 0, "endpoints")
    for value in blobs | commits:
        require(re.fullmatch("[a-f0-9]{40}", value), "git object id")
    for row in rows:
        name = row["blob"]
        require(row["same"] is True and row["depth"] == [167, 174]
                and row["overlap"] in ([191, 198], [187, 194]), name)
        if archive is None:
            continue
        raw = (archive / name).read_bytes()
        header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
        require(sha1(header + raw).hexdigest() == name, name)
        lines = raw.splitlines()
        part = b"".join(b"".join(lines[a - 1:b])
                        for a, b in [row["depth"], row["overlap"]])
        normalized = b"".join(part.split())
        require(len(normalized) == history["normalized_bytes"] and
                sha256(normalized).hexdigest() == history["normalized_sha256"], name)
    return {"snapshots": len(rows), "distinct_blobs": len(blobs)}


def check_pdf(items, archive):
    require(len({r["id"] for r in items}) == len(items), "duplicate id")
    for row in items:
        name = row["id"]
        require(re.fullmatch("[a-zA-Z0-9]+", name), name)
        require(re.fullmatch("[0-9a-f]{64}", row["sha256"]), name)
        if archive is not None:
            data = (archive / (name + ".pdf")).read_bytes()
            require(sha256(data).hexdigest() == row["sha256"], name)
    return len(items)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="local files, named by blob id or PDF id.pdf")
    archive = parser.parse_args().archive
    out = check_queries(load("queries.json"))
    out.update(check_history(load("history.json"), archive))
    out["pdf_records"] = check_pdf(load("pdf.json")["pdf"], archive)
    out["checked_external_bytes"] = archive is not None
    print(json.dumps(out, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
