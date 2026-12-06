"""Small path/serialization primitives shared by the local bridge."""
from __future__ import annotations
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import uuid

def now():
    return datetime.now(timezone.utc).isoformat()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def write_json(path, value):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+"."+uuid.uuid4().hex+".tmp")
    temporary.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    os.replace(temporary,path)

def identifier(value):
    if not isinstance(value,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,120}",value):
        raise ValueError("Invalid identifier")
    return value

def relative_path(value):
    if not isinstance(value,str) or not value or "\\" in value or ":" in value or "~" in value:
        raise ValueError("Use a plain relative POSIX path")
    if PureWindowsPath(value).is_absolute() or value.startswith("/"):
        raise ValueError("Absolute paths are not allowed")
    parts=value.split("/")
    reserved={"CON","PRN","AUX","NUL",*(f"COM{i}" for i in range(10)),*(f"LPT{i}" for i in range(10))}
    if any(p in {"",".",".."} or p.rstrip(" .")!=p or p.split(".")[0].upper() in reserved for p in parts):
        raise ValueError("Unsafe relative path")
    return Path(*parts)

def confined(root, value):
    root=Path(root).resolve()
    relative=relative_path(value)
    current=root
    for part in relative.parts:
        current=current/part
        if current.is_symlink() or getattr(current,"is_junction",lambda:False)():
            raise ValueError("Links are not allowed")
    if not current.resolve().is_relative_to(root):
        raise ValueError("Path escapes allowed directory")
    return current

def source_files(root):
    root=Path(root)
    roots=[root]+[root/name for name in ("scripts","tests","examples","references","docs")]
    found={}
    for base in roots:
        candidates=base.iterdir() if base==root else base.rglob("*") if base.exists() else []
        for path in candidates:
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            relative=path.relative_to(root).as_posix()
            if path.name.startswith(".env") or path.suffix.lower() not in {".py",".md",".json",".ps1",".toml",""} and path.name!=".gitignore":
                continue
            try:
                checked=confined(root,relative)
            except ValueError:
                continue
            found[relative]=checked
    return found

def fingerprint(root):
    return {name:digest(path.read_bytes()) for name,path in sorted(source_files(root).items())}
