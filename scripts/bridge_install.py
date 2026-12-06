"""Install the bridge using supported Codex MCP config and reviewed lifecycle hooks."""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
sys.dont_write_bytecode=True

def install_hooks(path,repo,feedback,scopes=(),python=sys.executable):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    existing=json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
    if not isinstance(existing,dict) or not isinstance(existing.get("hooks",{}),dict):
        raise ValueError("Existing hook config shape is invalid; preserved unchanged")
    command=[python,"-B",str(Path(repo)/"scripts"/"bridge_hook.py"),"--repo",str(repo),"--feedback",str(feedback)]
    for scope in scopes: command+=["--scope",str(scope)]
    command=subprocess.list2cmdline(command)
    hooks=existing.setdefault("hooks",{})
    for event in ("SessionStart","UserPromptSubmit","Stop"):
        groups=hooks.setdefault(event,[])
        if not isinstance(groups,list): raise ValueError("Invalid existing hook event")
        present=any(isinstance(group,dict) and any(h.get("command")==command for h in group.get("hooks",[])) for group in groups)
        if not present:
            groups.append({"hooks":[{"type":"command","command":command,"timeout":10,
                                     "statusMessage":"Blender Skill Feedback Bridge"}]})
    content=json.dumps(existing,ensure_ascii=False,indent=2)+"\n"
    if path.exists() and path.read_text(encoding="utf-8-sig")==content:
        return {"path":str(path),"changed":False}
    backup=None
    if path.exists():
        folder=path.parent/"bridge-config-backups"
        folder.mkdir(exist_ok=True)
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        backup=folder/("hooks-"+stamp+".json")
        shutil.copyfile(path,backup)
    path.write_text(content,encoding="utf-8")
    return {"path":str(path),"changed":True,"backup":str(backup) if backup else None}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--feedback",type=Path)
    parser.add_argument("--scope",type=Path,action="append",default=[])
    args=parser.parse_args()
    repo=args.repo.resolve()
    feedback=(args.feedback or repo.parent/"Blender_Master_Feedback").resolve()
    home=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")
    home.mkdir(parents=True,exist_ok=True)
    config=home/"config.toml"
    if config.exists():
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        backup=home/"bridge-config-backups"
        backup.mkdir(exist_ok=True)
        shutil.copyfile(config,backup/("config-"+stamp+".toml"))
    codex=shutil.which("codex")
    if not codex: raise RuntimeError("codex CLI is not on PATH")
    # Existing same-name server is preserved unless it is exactly this bridge.
    import tomllib
    before=tomllib.loads(config.read_text(encoding="utf-8-sig")) if config.exists() else {}
    old=before.get("mcp_servers",{}).get("blender_feedback")
    server_args=["-B",str(repo/"scripts"/"bridge_server.py"),"--repo",str(repo),"--feedback",str(feedback)]
    if old and (old.get("command")!=sys.executable or old.get("args")!=server_args):
        raise RuntimeError("A different blender_feedback server already exists; left unchanged")
    if not old:
        subprocess.run([codex,"mcp","add","blender_feedback","--",sys.executable,*server_args],check=True)
    # Extend only our table; preserve unrelated servers, credentials and notify.
    text=config.read_text(encoding="utf-8-sig")
    header="[mcp_servers.blender_feedback]"
    if header not in text: raise RuntimeError("MCP table was not created")
    start=text.index(header)+len(header)
    end=text.find("\n[",start)
    if end<0:end=len(text)
    block=text[start:end]
    if "tool_timeout_sec" not in block:
        text=text[:start]+"\ntool_timeout_sec = 900"+text[start:]
        config.write_text(text,encoding="utf-8")
    # Refresh only this server after reviewed infrastructure changes.
    import hashlib,re
    build=hashlib.sha256(b"".join(p.read_bytes() for p in sorted((repo/"scripts").rglob("*.py")) if "__pycache__" not in p.parts)).hexdigest()
    text=config.read_text(encoding="utf-8-sig")
    env_header="[mcp_servers.blender_feedback.env]"
    if env_header not in text:
        text+="\n"+env_header+"\nBLENDER_BRIDGE_BUILD = "+json.dumps(build)+"\n"
    else:
        a=text.index(env_header)+len(env_header); b=text.find("\n[",a)
        if b<0:b=len(text)
        block=text[a:b]
        line="BLENDER_BRIDGE_BUILD = "+json.dumps(build)
        if re.search(r"(?m)^BLENDER_BRIDGE_BUILD\s*=",block):
            block=re.sub(r"(?m)^BLENDER_BRIDGE_BUILD\s*=.*$",line,block)
        else: block+="\n"+line+"\n"
        text=text[:a]+block+text[b:]
    config.write_text(text,encoding="utf-8")
    result=install_hooks(home/"hooks.json",repo,feedback,[feedback,*args.scope])
    from skill_bridge.store import Bridge
    bridge=Bridge(repo,feedback,args.scope)
    bridge.sync_runs()
    print(json.dumps({"mcp_server":"blender_feedback","hook_config":result,
        "hook_trust":"REQUIRES_CODEX_REVIEW","status":bridge.status()},ensure_ascii=True))
    print("Review exact new hooks in Codex Settings > Hooks (or /hooks). No trust bypass was used.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
