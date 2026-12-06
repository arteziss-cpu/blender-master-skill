"""Fresh CLI backend for existing chats whose MCP tool list is cached."""
import argparse,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
from bridge_server import tool_call
from skill_bridge.store import Bridge

def main():
    for stream in (sys.stdin,sys.stdout):
        if hasattr(stream,"reconfigure"):stream.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--feedback",type=Path)
    parser.add_argument("--request",type=Path)
    args=parser.parse_args()
    request=json.loads(args.request.read_text(encoding="utf-8") if args.request else sys.stdin.read())
    bridge=Bridge(args.repo,args.feedback or args.repo.parent/"Blender_Master_Feedback")
    try:
        result=tool_call(bridge,request["name"],request.get("arguments",{}))
        print(json.dumps(result,ensure_ascii=False))
    except Exception as exc:
        from feedback_pipeline import redact
        print(json.dumps({"isError":True,"error":redact(type(exc).__name__+": "+str(exc))},ensure_ascii=False))
        return 1
    return 0
if __name__=="__main__":raise SystemExit(main())
