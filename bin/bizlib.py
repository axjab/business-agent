#!/usr/bin/env python3
"""Shared deterministic helpers for business-agent scripts. Standard library only."""
from __future__ import annotations

import contextlib
import datetime as _dt
import fcntl
import hashlib
import json
import os
import pwd
import re
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EXCLUDED_PARTS = {".git", ".cache", ".locks", "local", "secrets", "archive"}
PLAIN_RE = re.compile(r"^[A-Za-z0-9_./@+-]+$")


def data_dir() -> Path:
    raw = os.environ.get("BIZ_DATA_DIR")
    if raw:
        return Path(raw).expanduser().resolve()
    return (Path.home() / "data" / "business-agent").resolve()


def actor() -> str:
    return (os.environ.get("BIZ_ACTOR") or os_user()).strip()


def os_uid() -> int:
    """Return the real effective UID; never derive identity from environment variables."""
    return os.geteuid()


def os_user() -> str:
    """Resolve the effective UID through the OS account database."""
    try:
        return pwd.getpwuid(os.geteuid()).pw_name.strip()
    except KeyError:
        return f"uid-{os.geteuid()}"


def approver_allowed(policy: dict, uid: int | None = None, user: str | None = None) -> bool:
    """Check a numeric UID or passwd-resolved username against policy approvers."""
    if uid is None:
        uid = os_uid()
    if user is None:
        user = os_user()
    approvers = policy.get("approvers", []) if isinstance(policy, dict) else []
    if not isinstance(approvers, list):
        return False
    keys = {
        str(item).strip()
        for item in approvers
        if not isinstance(item, bool) and str(item).strip()
    }
    return str(uid) in keys or user in keys


def utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today() -> str:
    return _dt.date.today().isoformat()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def slugify(text: str, limit: int = 60) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (slug[:limit].rstrip("-")) or "untitled"


def read_json(path: Path, default=None):
    if not path.is_file():
        return default
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def write_json_atomic(path: Path, obj) -> None:
    write_text_atomic(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def write_bytes_atomic(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(raw)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_name, 0o640)
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_name, 0o640)
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


@contextlib.contextmanager
def file_lock(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def load_entities() -> dict:
    return read_json(REPO / "_meta" / "entities.json", {})


def parse_value(raw: str):
    value = raw.strip()
    if value == "":
        return ""
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [_unquote(part.strip()) for part in _split_inline(inner)]
    if value.startswith('"') and value.endswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1]
    if value == "true":
        return True
    if value == "false":
        return False
    return value


def _split_inline(inner: str) -> list[str]:
    parts, current, quoted = [], [], False
    escape = False
    for ch in inner:
        if escape:
            current.append(ch)
            escape = False
            continue
        if ch == "\\" and quoted:
            current.append(ch)
            escape = True
            continue
        if ch == '"':
            quoted = not quoted
            current.append(ch)
            continue
        if ch == "," and not quoted:
            parts.append("".join(current))
            current = []
            continue
        current.append(ch)
    parts.append("".join(current))
    return parts


def _unquote(value: str):
    if value.startswith('"') and value.endswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1]
    return value


def parse_frontmatter(text: str):
    """Return (frontmatter dict, body). Supports flat keys and inline/list values."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        if text.endswith("\n---"):
            end = len(text) - 4
            body = ""
        else:
            return {}, text
    else:
        body = text[end + 5:]
    block = text[4:end]
    meta: dict = {}
    current_key = None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.lstrip().startswith("- ") and current_key is not None:
            if meta.get(current_key) in ("", None):
                meta[current_key] = []
            if isinstance(meta[current_key], list):
                meta[current_key].append(_unquote(line.lstrip()[2:].strip()))
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            continue
        current_key = match.group(1)
        meta[current_key] = parse_value(match.group(2))
    return meta, body


def _fmt_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if text and PLAIN_RE.match(text) and text not in {"true", "false", "null"}:
        return text
    return json.dumps(text, ensure_ascii=False)


def dump_frontmatter(meta: dict) -> str:
    lines = ["---"]
    for key, value in meta.items():
        if isinstance(value, list):
            items = ", ".join(_fmt_scalar(item) for item in value)
            lines.append(f"{key}: [{items}]")
        else:
            lines.append(f"{key}: {_fmt_scalar(value)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def load_record(path: Path):
    text = path.read_text(encoding="utf-8")
    return parse_frontmatter(text)


def iter_data_files(data: Path, suffix: str = ".md", include_archive: bool = False):
    excluded = set(EXCLUDED_PARTS)
    if include_archive:
        excluded.discard("archive")
    for path in sorted(data.rglob(f"*{suffix}")):
        rel_parts = path.relative_to(data).parts
        if any(part in excluded for part in rel_parts):
            continue
        if path.is_file():
            yield path


def find_record(data: Path, record_id: str, include_archive: bool = False):
    """Return (path, meta, body, text) for a record id, or None."""
    for path in iter_data_files(data, ".md", include_archive=include_archive):
        text = path.read_text(encoding="utf-8", errors="replace")
        meta, body = parse_frontmatter(text)
        if str(meta.get("id", "")) == record_id:
            return path, meta, body, text
    return None


def jsonl_append(path: Path, record: dict) -> dict:
    """Append one JSON object with monotonic seq and prev_hash under a file lock."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with file_lock(path.parent / f".{path.name}.lock"):
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        lines = [line for line in existing.splitlines() if line.strip()]
        last_seq = 0
        last_hash = ""
        for line in lines:
            last_hash = sha256_text(line)
            try:
                last_seq = max(last_seq, int(json.loads(line).get("seq", 0)))
            except (json.JSONDecodeError, TypeError, ValueError):
                continue
        payload = dict(record)
        payload["seq"] = last_seq + 1
        payload.setdefault("ts", utc_now())
        payload.setdefault("actor", actor())
        payload["prev_hash"] = last_hash
        line = json.dumps(payload, sort_keys=True, ensure_ascii=False)
        prefix = "\n" if existing and not existing.endswith("\n") else ""
        with path.open("a", encoding="utf-8") as fh:
            fh.write(prefix + line + "\n")
            fh.flush()
            os.fsync(fh.fileno())
    return payload


def truthy(value) -> bool:
    return value is True or str(value).strip().lower() in ("true", "yes", "1")


def validate_contact_guard(data: Path, action: dict) -> tuple[bool, str]:
    """Re-check contact existence, do-not-contact, consent and target-email match."""
    kind = str(action.get("kind", ""))
    contact_id = str(action.get("contact", "")).strip()
    target = str(action.get("target", "")).strip()
    if not contact_id:
        if kind == "send_email":
            return False, "send_email requires a --contact record with email and consent_basis"
        return True, ""
    found = find_record(data, contact_id)
    if not found:
        return False, f"contact record not found: {contact_id}"
    _, meta, _, _ = found
    if truthy(meta.get("do_not_contact", False)):
        return False, f"Contact {contact_id} is marked do_not_contact; refusing outreach."
    email = str(meta.get("email", "")).strip()
    if kind == "send_email":
        if not email:
            return False, f"Contact {contact_id} has no email; target cannot be verified."
        if not target:
            return False, f"send_email requires --target matching contact {contact_id} email {email}."
        if target.lower() != email.lower():
            return False, f"target '{target}' does not match contact {contact_id} email '{email}'."
        if not str(meta.get("consent_basis", "")).strip():
            return False, f"Contact {contact_id} has no consent_basis recorded for email outreach."
    elif target and email and target.lower() != email.lower():
        return False, f"target '{target}' does not match contact {contact_id} email '{email}'."
    return True, ""


def adapter_digest(adapter: dict) -> str:
    return sha256_text(canonical_json(adapter))


def get_adapter(data: Path, kind: str) -> dict | None:
    """Return a complete adapter config (command + separate verify_command) or None."""
    adapters = read_json(data / "config" / "adapters.json", {}) or {}
    actions = adapters.get("actions") if isinstance(adapters, dict) else {}
    adapter = actions.get(kind) if isinstance(actions, dict) else None
    if not isinstance(adapter, dict):
        return None
    command = adapter.get("command")
    verify = adapter.get("verify_command")
    if not isinstance(command, list) or not command or not all(isinstance(p, str) and p for p in command):
        return None
    if not isinstance(verify, list) or not verify or not all(isinstance(p, str) and p for p in verify):
        return None
    return adapter


def approval_key(approval: dict) -> str:
    uid = approval.get("approver_uid")
    if uid is not None and str(uid).strip():
        return f"uid:{uid}"
    return f"user:{approval.get('approver', '')}"


def approval_authorized(policy: dict, approval: dict) -> bool:
    approvers = policy.get("approvers", []) if isinstance(policy, dict) else []
    if not isinstance(approvers, list):
        return False
    keys = {str(item).strip() for item in approvers if not isinstance(item, bool) and str(item).strip()}
    uid = approval.get("approver_uid")
    if uid is not None and str(uid).strip() in keys:
        return True
    return str(approval.get("approver", "")).strip() in keys


def action_digest(action: dict) -> str:
    payload = {
        "kind": action.get("kind", ""),
        "summary": action.get("summary", ""),
        "target": action.get("target", ""),
        "content": action.get("content", ""),
        "amount_cad": action.get("amount_cad", None),
        "contact": action.get("contact", ""),
        "data_classes": action.get("data_classes", []),
        "adapter_sha256": action.get("adapter_sha256", ""),
    }
    return sha256_text(canonical_json(payload))


def required_approvals(action: dict, policy: dict) -> int:
    amount = action.get("amount_cad")
    threshold = policy.get("two_person_above_cad")
    if isinstance(amount, (int, float)) and isinstance(threshold, (int, float)) and amount > threshold:
        return 2
    return 1


def action_dirs(data: Path) -> dict:
    return {
        "pending": data / "actions" / "pending",
        "approved": data / "actions" / "approved",
        "rejected": data / "actions" / "rejected",
        "executed": data / "actions" / "executed",
    }


def find_action(data: Path, action_id: str):
    for status, folder in action_dirs(data).items():
        path = folder / f"{action_id}.json"
        if path.is_file():
            return status, path, read_json(path)
    return None, None, None


def append_audit(data: Path, event: str, **fields) -> None:
    record = {"event": event, **fields}
    jsonl_append(data / "log" / "audit.jsonl", record)


def repo_relative(path: Path) -> str:
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)
