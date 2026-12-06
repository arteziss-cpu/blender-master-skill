"""Codex lifecycle entrypoint. Reads one JSON input; outputs only hook JSON."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
from skill_bridge.store import Bridge

def main():
    for stream in (sys.stdin,sys.stdout):
        if hasattr(stream,"reconfigure"): stream.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--feedback",type=Path)
    parser.add_argument("--scope",type=Path,action="append",default=[])
    args=parser.parse_args()
    try:
        event=json.loads(sys.stdin.read(1024*1024))
        bridge=Bridge(args.repo,args.feedback or args.repo.parent/"Blender_Master_Feedback",args.scope)
        if not __import__("os").environ.get("BLENDER_BRIDGE_VALIDATION"):
            output=bridge.record_hook(event)
        else: output={}
    except Exception as exc:
        # Hook failure must not block unrelated work or emit invalid Stop plaintext.
        print("Skill Feedback Bridge hook error: "+type(exc).__name__,file=sys.stderr)
        output={"systemMessage":"Skill Feedback Bridge could not record this event; inspect the local bridge."}
    print(json.dumps(output,ensure_ascii=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
