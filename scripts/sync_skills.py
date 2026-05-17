#!/usr/bin/env python3
"""Sync skills between this git repo and Claude chat (Skills API).

Single source of truth = .claude/skills/<name>/ in this repo.

  - Claude Code picks skills up from .claude/skills automatically (git pull = sync).
  - This script pushes the same folders to your Claude account (chat) via the
    Skills API. The API is metadata-only on read, so the repo is authoritative;
    you cannot pull skill bodies back down.

Usage:
  python scripts/sync_skills.py list                 # remote skills (metadata)
  python scripts/sync_skills.py push [name ...]      # push all, or named skills
  python scripts/sync_skills.py link                 # symlink skills into ~/.claude/skills
  python scripts/sync_skills.py import PATH [--name N]  # copy a folder/zip into the repo

Requires ANTHROPIC_API_KEY in the environment for `list` and `push`.
Stdlib only — no pip install needed.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import shutil
import sys
import urllib.error
import urllib.request
import uuid
import zipfile
from pathlib import Path

API_BASE = "https://api.anthropic.com"
HEADERS = {
    "anthropic-version": "2023-06-01",
    "anthropic-beta": "skills-2025-10-02",
}

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
STATE_FILE = SKILLS_DIR / ".skill-ids.json"


def _api_key() -> str:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("ANTHROPIC_API_KEY is not set in the environment.")
    return key


def _load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {}


def _save_state(state: dict) -> None:
    STATE_FILE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def _request(method: str, path: str, *, multipart: list | None = None) -> dict:
    url = f"{API_BASE}{path}"
    headers = dict(HEADERS)
    headers["x-api-key"] = _api_key()
    data = None
    if multipart is not None:
        boundary = uuid.uuid4().hex
        body = io.BytesIO()
        for field in multipart:
            body.write(f"--{boundary}\r\n".encode())
            if field["type"] == "text":
                body.write(
                    f'Content-Disposition: form-data; name="{field["name"]}"\r\n\r\n'.encode()
                )
                body.write(field["value"].encode())
                body.write(b"\r\n")
            else:  # file
                body.write(
                    f'Content-Disposition: form-data; name="{field["name"]}"; '
                    f'filename="{field["filename"]}"\r\n'.encode()
                )
                body.write(b"Content-Type: application/zip\r\n\r\n")
                body.write(field["content"])
                body.write(b"\r\n")
        body.write(f"--{boundary}--\r\n".encode())
        data = body.getvalue()
        headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"API {method} {path} failed: {e.code} {e.read().decode()}")


def _zip_skill(skill_dir: Path) -> bytes:
    """Zip a skill folder so the archive root is <name>/... (API requirement)."""
    name = skill_dir.name
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(skill_dir.rglob("*")):
            if p.is_file():
                zf.write(p, arcname=f"{name}/{p.relative_to(skill_dir)}")
    return buf.getvalue()


def _skill_dirs(names: list[str]) -> list[Path]:
    if names:
        dirs = [SKILLS_DIR / n for n in names]
        for d in dirs:
            if not (d / "SKILL.md").exists():
                sys.exit(f"No SKILL.md in {d}")
        return dirs
    return sorted(
        d for d in SKILLS_DIR.iterdir() if d.is_dir() and (d / "SKILL.md").exists()
    )


def cmd_list(_args) -> None:
    data = _request("GET", "/v1/skills")
    for s in data.get("data", []):
        print(
            f'{s.get("id"):<40} {s.get("source",""):<8} '
            f'{s.get("display_title","")}  (v{s.get("latest_version","?")})'
        )


def cmd_push(args) -> None:
    state = _load_state()
    for skill_dir in _skill_dirs(args.names):
        name = skill_dir.name
        payload = _zip_skill(skill_dir)
        file_field = {
            "type": "file",
            "name": "files[]",
            "filename": f"{name}.zip",
            "content": payload,
        }
        skill_id = state.get(name)
        if skill_id:
            res = _request(
                "POST", f"/v1/skills/{skill_id}/versions", multipart=[file_field]
            )
            print(f"updated  {name} -> {skill_id} (v{res.get('version','?')})")
        else:
            res = _request(
                "POST",
                "/v1/skills",
                multipart=[
                    {"type": "text", "name": "display_title", "value": name},
                    file_field,
                ],
            )
            skill_id = res.get("id")
            state[name] = skill_id
            _save_state(state)
            print(f"created  {name} -> {skill_id} (v{res.get('version','?')})")


def cmd_link(_args) -> None:
    dest_root = Path.home() / ".claude" / "skills"
    dest_root.mkdir(parents=True, exist_ok=True)
    for skill_dir in _skill_dirs([]):
        link = dest_root / skill_dir.name
        if link.is_symlink() or link.exists():
            if link.is_symlink():
                link.unlink()
            else:
                print(f"skip {link} (real dir, not a symlink)")
                continue
        link.symlink_to(skill_dir)
        print(f"linked {link} -> {skill_dir}")


def cmd_import(args) -> None:
    src = Path(args.path).expanduser().resolve()
    if not src.exists():
        sys.exit(f"No such path: {src}")
    name = args.name
    if src.suffix == ".zip":
        with zipfile.ZipFile(src) as zf:
            top = {Path(n).parts[0] for n in zf.namelist() if n.strip("/")}
            name = name or (top.pop() if len(top) == 1 else None)
            if not name:
                sys.exit("Pass --name; zip has no single top-level folder.")
            dest = SKILLS_DIR / name
            dest.mkdir(parents=True, exist_ok=True)
            zf.extractall(SKILLS_DIR if len(top) == 1 else dest)
    else:
        name = name or src.name
        dest = SKILLS_DIR / name
        shutil.copytree(src, dest, dirs_exist_ok=True)
    if not (SKILLS_DIR / name / "SKILL.md").exists():
        print(f"WARNING: {SKILLS_DIR / name}/SKILL.md missing — fix before push.")
    print(f"imported {name} into {SKILLS_DIR / name}")


def main() -> None:
    p = argparse.ArgumentParser(description="Sync skills with Claude chat.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(func=cmd_list)
    pp = sub.add_parser("push")
    pp.add_argument("names", nargs="*")
    pp.set_defaults(func=cmd_push)
    sub.add_parser("link").set_defaults(func=cmd_link)
    ip = sub.add_parser("import")
    ip.add_argument("path")
    ip.add_argument("--name")
    ip.set_defaults(func=cmd_import)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
