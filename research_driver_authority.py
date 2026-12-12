#!/usr/bin/env python3
"""Source-backed Driver authority for Enterprise Math control actions.

Driver-ID syntax is an identity handle, not authority. New Driver control actions
must bind to immutable project-side records derived from GitHub Issue #240 server
comment metadata authorized by the existing control-event allowlist. Global
Knowledge and GitHub App metadata remain provenance only.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
CONTRACT = "research_driver_authority_contract.json"
CONTROL_POLICY = "research_control_event_authorization.json"
LEGACY_REVIEWS = "research_driver_followup_legacy_reviews.json"
RECORD_ROOT = "research_driver_authority_records"
COMPATIBILITY = "research_driver_authority_compatibility.json"
COMPATIBILITY_SCHEMA = "ENTERPRISE_MATH_DRIVER_AUTHORITY_COMPATIBILITY_V1"
CONTRACT_SCHEMA = "ENTERPRISE_MATH_DRIVER_AUTHORITY_CONTRACT_V1"
RECORD_SCHEMA = "ENTERPRISE_MATH_DRIVER_AUTHORITY_RECORD_V1"
EVENT_SCHEMA = "ENTERPRISE_MATH_DRIVER_AUTH_EVENT_V1"
EVENTS = {"AUTHORIZE", "REVOKE"}
DRIVER_RE = re.compile(r"^EM-DVR-[A-Z0-9]{4,8}$")


class DriverAuthorityError(ValueError):
    pass


def _load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise DriverAuthorityError(f"{path}: JSON object required")
    return value


def _parse_time(value: Any, label: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise DriverAuthorityError(f"{label} is required")
    try:
        dt = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except Exception as exc:
        raise DriverAuthorityError(f"invalid {label}: {value!r}") from exc
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _sha256_text(value: str) -> str:
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def _record_id(driver_id: str, event: str, comment_id: int) -> str:
    raw = f"{driver_id}\0{event}\0{comment_id}".encode("utf-8")
    return "DA-" + hashlib.sha256(raw).hexdigest()[:20].upper()


def contract_enabled(root: Path = ROOT) -> bool:
    return (root / CONTRACT).exists()


def contract(root: Path = ROOT) -> dict[str, Any] | None:
    path = root / CONTRACT
    if not path.exists():
        return None
    value = _load(path)
    if value.get("schema") != CONTRACT_SCHEMA:
        raise DriverAuthorityError("unexpected Driver authority contract schema")
    if value.get("status") not in {"ACTIVE_CANONICAL_CANDIDATE", "ACTIVE_CANONICAL"}:
        raise DriverAuthorityError("Driver authority contract is not active")
    if value.get("repository") != "awdawmip/enterprise-math" or value.get("control_issue") != 240:
        raise DriverAuthorityError("Driver authority repository/issue boundary drifted")
    if value.get("source_event_schema") != EVENT_SCHEMA or value.get("record_schema") != RECORD_SCHEMA:
        raise DriverAuthorityError("Driver authority schema boundary drifted")
    if value.get("global_knowledge_runtime_authority") is not False:
        raise DriverAuthorityError("Global Knowledge may not grant project runtime authority")
    if value.get("github_app_runtime_authority") is not False:
        raise DriverAuthorityError("GitHub App metadata may not grant Driver authority")
    return value


def control_policy(root: Path = ROOT) -> dict[str, Any]:
    path = root / CONTROL_POLICY
    value = _load(path)
    if value.get("schema") != "ENTERPRISE_MATH_CONTROL_EVENT_AUTHORIZATION_V1":
        raise DriverAuthorityError("unexpected control-event authorization schema")
    if value.get("status") != "ACTIVE_CANONICAL":
        raise DriverAuthorityError("control-event authorization policy is not active")
    if value.get("repository") != "awdawmip/enterprise-math" or value.get("issue") != 240:
        raise DriverAuthorityError("control-event authorization repository/issue boundary drifted")
    if value.get("mode") != "EXACT_SERVER_AUTHOR_ALLOWLIST":
        raise DriverAuthorityError("unsupported control-event authorization mode")
    return value


def legacy_review_ids(root: Path = ROOT) -> set[str]:
    path = root / LEGACY_REVIEWS
    if not path.exists():
        return set()
    value = _load(path)
    ids = value.get("review_ids")
    if not isinstance(ids, list) or any(not isinstance(item, str) or not item for item in ids):
        raise DriverAuthorityError("legacy review baseline is invalid")
    return set(ids)


def _git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("ascii")
    return "sha1:" + hashlib.sha1(header + data).hexdigest()


def _compatibility_aliases(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    path = root / COMPATIBILITY
    if not path.exists():
        return {}
    value = _load(path)
    if value.get("schema") != COMPATIBILITY_SCHEMA or value.get("status") != "ACTIVE":
        raise DriverAuthorityError(f"{COMPATIBILITY}: wrong schema/status")
    for flag in ("working_truth_granted", "foundation_authority_granted", "canonical_promotion_granted"):
        if value.get(flag) is not False:
            raise DriverAuthorityError(f"{COMPATIBILITY}: cannot grant {flag}")
    rows = value.get("id_aliases")
    if not isinstance(rows, list):
        raise DriverAuthorityError(f"{COMPATIBILITY}: id_aliases must be a list")
    out: dict[str, dict[str, Any]] = {}
    raw_ids: set[str] = set()
    normalized_ids: set[str] = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise DriverAuthorityError(f"{COMPATIBILITY}: alias {index} must be object")
        rel = row.get("record_path")
        raw_id = row.get("raw_authority_record_id")
        normalized = row.get("normalized_authority_record_id")
        blob = row.get("record_blob_sha1")
        if not all(isinstance(x, str) and x for x in (rel, raw_id, normalized, blob)):
            raise DriverAuthorityError(f"{COMPATIBILITY}: alias {index} missing exact pins")
        if rel in out or raw_id in raw_ids or normalized in normalized_ids:
            raise DriverAuthorityError(f"{COMPATIBILITY}: duplicate alias identity")
        out[rel] = row
        raw_ids.add(raw_id)
        normalized_ids.add(normalized)
    return out


def iter_records(root: Path = ROOT) -> list[dict[str, Any]]:
    from control_plane.research_read_view import source_rows
    return source_rows(root, "driver_authority_source_records", lambda: _read_records(root))


def _read_records(root: Path) -> list[dict[str, Any]]:
    directory = root / RECORD_ROOT
    if not directory.exists():
        return []
    aliases = _compatibility_aliases(root)
    used: set[str] = set()
    out: list[dict[str, Any]] = []
    for path in sorted(directory.glob("*/*.json")):
        value = _load(path)
        rel = path.relative_to(root).as_posix()
        alias = aliases.get(rel)
        if alias is not None:
            raw_id = value.get("authority_record_id")
            if raw_id != alias["raw_authority_record_id"]:
                raise DriverAuthorityError(f"{COMPATIBILITY}: {rel} raw authority_record_id drift")
            if _git_blob_sha1(path) != alias["record_blob_sha1"]:
                raise DriverAuthorityError(f"{COMPATIBILITY}: {rel} immutable authority record blob drift")
            driver_id = value.get("driver_id")
            event = value.get("event")
            comment_id = value.get("source_comment_id")
            if not isinstance(driver_id, str) or not isinstance(event, str) or type(comment_id) is not int:
                raise DriverAuthorityError(f"{COMPATIBILITY}: {rel} cannot recompute normalized authority id")
            expected = _record_id(driver_id, event, comment_id)
            if expected != alias["normalized_authority_record_id"]:
                raise DriverAuthorityError(f"{COMPATIBILITY}: {rel} normalized authority id does not equal current formula")
            if raw_id == expected:
                raise DriverAuthorityError(f"{COMPATIBILITY}: {rel} alias is stale because raw id is already canonical")
            value["_raw_authority_record_id"] = raw_id
            value["authority_record_id"] = expected
            used.add(rel)
        value["_record_path"] = rel
        out.append(value)
    unused = sorted(set(aliases) - used)
    if unused:
        raise DriverAuthorityError(f"{COMPATIBILITY}: stale alias path(s): {unused}")
    return out


def _server_author_allowed(author: dict[str, Any], root: Path) -> bool:
    policy = control_policy(root)
    entries = policy.get("authorized_server_authors")
    if not isinstance(entries, list):
        return False
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        associations = entry.get("author_association")
        if (
            author.get("login") == entry.get("login")
            and author.get("user_id") == entry.get("user_id")
            and isinstance(associations, list)
            and author.get("author_association") in associations
        ):
            return True
    return False


def validate_record(record: dict[str, Any], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    prefix = str(record.get("_record_path") or record.get("authority_record_id") or "<driver-authority>")
    if record.get("record_schema") != RECORD_SCHEMA:
        errors.append(f"{prefix}: wrong record schema")
    driver_id = record.get("driver_id")
    if not isinstance(driver_id, str) or not DRIVER_RE.fullmatch(driver_id):
        errors.append(f"{prefix}: driver_id must use EM-DVR-* syntax")
    event = record.get("event")
    if event not in EVENTS:
        errors.append(f"{prefix}: invalid authority event")
    if record.get("scope") != "CONTROL_PLANE" or record.get("authority") != "RESEARCH_DRIVER":
        errors.append(f"{prefix}: invalid Driver authority scope")
    comment_id = record.get("source_comment_id")
    if type(comment_id) is not int or comment_id <= 0:
        errors.append(f"{prefix}: source_comment_id must be positive integer")
    if isinstance(driver_id, str) and isinstance(event, str) and type(comment_id) is int:
        expected = _record_id(driver_id, event, comment_id)
        if record.get("authority_record_id") != expected:
            errors.append(f"{prefix}: authority_record_id mismatch")
    if record.get("source_repository") != "awdawmip/enterprise-math" or record.get("source_issue") != 240:
        errors.append(f"{prefix}: source repository/issue boundary mismatch")
    expected_issue_url = "https://api.github.com/repos/awdawmip/enterprise-math/issues/240"
    if record.get("source_issue_url") != expected_issue_url:
        errors.append(f"{prefix}: source_issue_url mismatch")
    if type(comment_id) is int:
        expected_comment_url = f"https://api.github.com/repos/awdawmip/enterprise-math/issues/comments/{comment_id}"
        if record.get("source_comment_url") != expected_comment_url:
            errors.append(f"{prefix}: source_comment_url mismatch")
    body = record.get("source_body")
    if not isinstance(body, str):
        errors.append(f"{prefix}: source_body is required")
    else:
        if record.get("source_body_sha256") != _sha256_text(body):
            errors.append(f"{prefix}: source body digest mismatch")
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            payload = None
            errors.append(f"{prefix}: source body is not JSON")
        if isinstance(payload, dict):
            if payload.get("schema") != EVENT_SCHEMA:
                errors.append(f"{prefix}: source event schema mismatch")
            for field in ("event", "driver_id", "scope", "authority"):
                if payload.get(field) != record.get(field):
                    errors.append(f"{prefix}: source body field mismatch: {field}")
            succession = payload.get("succession")
            if succession is not None:
                required = {"previous_driver_id", "previous_authority_record_id", "previous_source_comment_id", "session_id", "reason"}
                if (event != "AUTHORIZE" or not isinstance(succession, dict)
                        or set(succession) != required
                        or not isinstance(succession.get("previous_driver_id"), str)
                        or not DRIVER_RE.fullmatch(succession["previous_driver_id"])
                        or succession.get("previous_driver_id") == driver_id
                        or type(succession.get("previous_source_comment_id")) is not int
                        or type(comment_id) is not int
                        or succession["previous_source_comment_id"] <= 0
                        or succession["previous_source_comment_id"] >= comment_id
                        or not all(isinstance(succession.get(key), str) and succession[key].strip()
                                   for key in ("previous_authority_record_id", "session_id", "reason"))):
                    errors.append(f"{prefix}: invalid exact Driver succession envelope")
    try:
        created = _parse_time(record.get("source_created_at"), "source_created_at")
        updated = _parse_time(record.get("source_updated_at"), "source_updated_at")
        if created != updated or record.get("edited") is not False:
            errors.append(f"{prefix}: edited Driver authority event is not valid authority")
    except DriverAuthorityError as exc:
        errors.append(f"{prefix}: {exc}")
    author = record.get("source_server_author")
    if not isinstance(author, dict) or not _server_author_allowed(author, root):
        errors.append(f"{prefix}: source server author is not control-authorized")
    if record.get("server_authenticated") is not True or record.get("control_authorized") is not True:
        errors.append(f"{prefix}: server authentication/control authorization missing")
    if record.get("github_app_is_authority") is not False:
        errors.append(f"{prefix}: GitHub App metadata cannot be authority")
    if record.get("global_knowledge_is_authority") is not False:
        errors.append(f"{prefix}: Global Knowledge cannot be project authority")
    for field in ("working_truth_granted", "foundation_authority_granted", "canonical_promotion_granted"):
        if record.get(field) is not False:
            errors.append(f"{prefix}: {field} must be false")
    return errors


_EVENT_BATCH = ContextVar("driver_authority_event_batch", default=None)


def _event_stamp(root: Path):
    paths = [root / p for p in (CONTRACT, CONTROL_POLICY, COMPATIBILITY, LEGACY_REVIEWS)]
    paths.extend((root / RECORD_ROOT).glob("*/*.json"))
    return {p.relative_to(root): hashlib.sha256(p.read_bytes()).digest()
            for p in paths if p.is_file()}


@contextmanager
def _event_batch(root: Path):
    """One read-only receipt or review pass over a byte-checked event set.

    Only validated historical events are shared. Each query independently
    resolves its timestamp, observed comment boundary, and succession chain.
    """
    target = root.resolve()
    active = _EVENT_BATCH.get()
    if active and active["root"] == target:
        yield
        return
    stamp = _event_stamp(root)
    batch = {"root": target}
    token = _EVENT_BATCH.set(batch)
    try:
        yield
    finally:
        batch.clear()  # Also expire any inherited context.
        _EVENT_BATCH.reset(token)
        if stamp != _event_stamp(root):
            raise DriverAuthorityError("Driver event inputs changed during validation")


def valid_records(root: Path = ROOT) -> list[dict[str, Any]]:
    batch = _EVENT_BATCH.get()
    if not batch or batch["root"] != root.resolve():
        return _validate_events(root)
    readers = (iter_records, _read_records, _load, _compatibility_aliases, _git_blob_sha1,
               validate_record, _server_author_allowed, control_policy, _validate_events)
    if batch.get("readers") == readers:
        return copy.deepcopy(batch["events"])
    rows = _validate_events(root)
    batch.update(readers=readers, events=copy.deepcopy(rows))
    return rows


def _validate_events(root: Path) -> list[dict[str, Any]]:
    rows = iter_records(root)
    errors: list[str] = []
    seen_ids: set[str] = set()
    seen_comments: set[int] = set()
    for row in rows:
        errors.extend(validate_record(row, root))
        rid = row.get("authority_record_id")
        cid = row.get("source_comment_id")
        if isinstance(rid, str):
            if rid in seen_ids:
                errors.append(f"duplicate authority_record_id: {rid}")
            seen_ids.add(rid)
        if type(cid) is int:
            if cid in seen_comments:
                errors.append(f"duplicate source_comment_id: {cid}")
            seen_comments.add(cid)
    if errors:
        raise DriverAuthorityError("; ".join(errors))
    return rows


def active_authority_at(driver_id: str, at: str, root: Path = ROOT, *,
                        through_comment_id: int | None = None) -> dict[str, Any] | None:
    if not contract_enabled(root):
        return None
    contract(root)
    normalized = driver_id.strip().upper()
    if not DRIVER_RE.fullmatch(normalized):
        return None
    instant = _parse_time(at, "authority check time")
    if through_comment_id is not None and (type(through_comment_id) is not int or through_comment_id <= 0):
        raise DriverAuthorityError("authority observation boundary must be an actual positive server comment ID")
    rows = []
    for row in valid_records(root):
        if through_comment_id is not None and row["source_comment_id"] > through_comment_id:
            continue
        created = _parse_time(row.get("source_created_at"), "source_created_at")
        if created <= instant:
            rows.append(row)
    rows.sort(key=lambda item: int(item["source_comment_id"]))
    active: dict[str, dict[str, Any]] = {}
    for row in rows:
        actor = row["driver_id"]
        if row["event"] == "REVOKE":
            active.pop(actor, None)
            continue
        payload = json.loads(row["source_body"])
        succession = payload.get("succession") if isinstance(payload, dict) else None
        if succession is not None:
            predecessor = active.get(succession["previous_driver_id"])
            if (predecessor is None
                    or predecessor["authority_record_id"] != succession["previous_authority_record_id"]
                    or predecessor["source_comment_id"] != succession["previous_source_comment_id"]
                    or actor in active):
                # A losing CAS is durable history, never a second active owner.
                continue
            active.pop(succession["previous_driver_id"])
        active[actor] = row
    return active.get(normalized)


def require_active_driver(driver_id: str, at: str, root: Path = ROOT, *,
                          through_comment_id: int | None = None) -> dict[str, Any] | None:
    if not contract_enabled(root):
        return None
    authority = active_authority_at(driver_id, at, root, through_comment_id=through_comment_id)
    if authority is None:
        raise DriverAuthorityError(
            f"Driver {driver_id!r} has no source-backed ACTIVE authority at {at}"
        )
    return authority


def review_authority_errors(review: dict[str, Any], root: Path = ROOT) -> list[str]:
    if not contract_enabled(root):
        return []
    review_id = review.get("review_id")
    if isinstance(review_id, str) and review_id in legacy_review_ids(root):
        return []
    prefix = str(review.get("_review_path") or review_id or "<review>")
    driver_id = review.get("driver_id")
    reviewed_at = review.get("reviewed_at")
    if not isinstance(driver_id, str) or not DRIVER_RE.fullmatch(driver_id.strip().upper()):
        return [f"{prefix}: post-cutover review driver_id must use EM-DVR-* syntax"]
    if not isinstance(reviewed_at, str) or not reviewed_at:
        return [f"{prefix}: post-cutover review reviewed_at is required"]
    try:
        receipt = review.get("write_authorization")
        boundary = receipt.get("authority_observed_through_comment_id") if isinstance(receipt, dict) and receipt.get("schema") == "ENTERPRISE_MATH_CONTROL_WRITE_AUTHORIZATION_V1" else None
        authority = require_active_driver(driver_id, reviewed_at, root, through_comment_id=boundary)
    except DriverAuthorityError as exc:
        return [f"{prefix}: {exc}"]
    if authority is None:
        return [f"{prefix}: Driver authority enforcement unexpectedly disabled"]
    if review.get("driver_authority_record_id") != authority.get("authority_record_id"):
        return [f"{prefix}: driver_authority_record_id does not pin active authority"]
    if review.get("driver_authority_source_comment_id") != authority.get("source_comment_id"):
        return [f"{prefix}: driver_authority_source_comment_id does not pin active authority"]
    return []


def audit(root: Path = ROOT) -> list[str]:
    if not contract_enabled(root):
        return []
    errors: list[str] = []
    try:
        contract(root)
        rows = valid_records(root)
    except Exception as exc:
        return [str(exc)]
    if not rows:
        errors.append("Driver authority contract is active but no authority records exist")
    try:
        from tools import research_result_records as result_records
        reviews = result_records.iter_reviews(root)
    except Exception as exc:
        errors.append(f"cannot load canonical review view: {exc}")
        return errors
    for review in reviews:
        errors.extend(review_authority_errors(review, root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Enterprise Math source-backed Driver authority")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit")
    check = sub.add_parser("check")
    check.add_argument("--driver-id", required=True)
    check.add_argument("--at", required=True)
    args = parser.parse_args(argv)
    if args.command == "audit":
        errors = audit(ROOT)
        if errors:
            for error in errors:
                print("ERROR:", error)
            return 1
        print(f"PASS: source-backed Driver authority valid ({len(iter_records(ROOT))} record(s)).")
        return 0
    authority = require_active_driver(args.driver_id, args.at, ROOT)
    print(json.dumps(authority, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except DriverAuthorityError as exc:
        print("ERROR:", exc, file=sys.stderr)
        raise SystemExit(1)
