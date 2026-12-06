"""Prepare/test/apply additive Skill changes with backups and conflict detection."""
from __future__ import annotations
import ast
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid
from .common import now,digest,identifier,relative_path,confined,source_files,fingerprint,read_json,write_json

def allowed_update_path(value):
    p=relative_path(value)
    if value in {"SKILL.md","README.md","VERSION","CHANGELOG.md","asset_profile.example.json"}: return p
    if p.parts[0] in {"references","docs"} and p.suffix==".md": return p
    if p.parts[0] in {"scripts","tests","examples"} and p.suffix==".py":
        if p.parts[0]=="scripts" and (len(p.parts)>2 or p.name.casefold().startswith("bridge_")):
            raise ValueError("Bridge control code cannot update itself through MCP")
        return p
    raise ValueError("File is outside the update allowlist")

def version(value):
    match=re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)",value.strip())
    if not match: raise ValueError("Version must use X.Y.Z")
    return tuple(map(int,match.groups()))

def plan_binding(plan):
    return digest(json.dumps({k:plan[k] for k in ("update_id","version","base","candidate","worker_id","feedback_ids","git_base") if k in plan},sort_keys=True).encode("utf-8"))

def sandbox_command(snapshot,tmp,command):
    codex=shutil.which("codex")
    if not codex: raise RuntimeError("Codex sandbox is required; validation fails closed")
    fs={snapshot.as_posix():"write",tmp.as_posix():"write"}
    return [codex,"sandbox","-P","bridge-validation","-C",str(snapshot),
            "-c",'permissions.bridge-validation.extends=":read-only"',
            "-c","permissions.bridge-validation.filesystem="+"{"+",".join(json.dumps(k)+"="+json.dumps(v) for k,v in fs.items())+"}",
            "-c","permissions.bridge-validation.network.enabled=false","--",*command]

class UpdateMixin:
    def update_dir(self,update_id):
        return confined(self.feedback/"updates",identifier(update_id))
    def prepare_update(self,changes,reason,worker_id=None):
        self.require_maintenance(worker_id)
        if self.policy().get("auto_publish") and self.pending_publications():
            raise ValueError("Retry pending publication before preparing another update")
        if not isinstance(reason,str) or not reason.strip(): raise ValueError("Reason required")
        if not isinstance(changes,dict) or not 2<=len(changes)<=30: raise ValueError("Provide 2..30 text files")
        if "VERSION" not in changes or "CHANGELOG.md" not in changes:
            raise ValueError("Every update needs VERSION and CHANGELOG.md")
        if not isinstance(changes["VERSION"],str) or version(changes["VERSION"])<=version((self.repo/"VERSION").read_text()):
            raise ValueError("Version must increase")
        seen=set()
        for name,text in changes.items():
            allowed_update_path(name)
            if name.casefold() in seen: raise ValueError("Duplicate case-insensitive path")
            seen.add(name.casefold())
            target=confined(self.repo,name)
            if target.exists() and not target.is_file(): raise ValueError("Target must be a file")
            if not isinstance(text,str) or len(text.encode("utf-8"))>1024*1024:
                raise ValueError("Each proposal must be UTF-8 text up to 1 MiB")
            if name.endswith(".py"): ast.parse(text,filename=name)
        uid="update_"+uuid.uuid4().hex
        directory=self.update_dir(uid)
        directory.mkdir(parents=True)
        base=fingerprint(self.repo)
        candidate={}
        for name,text in changes.items():
            proposed=confined(directory/"proposed",name)
            proposed.parent.mkdir(parents=True,exist_ok=True)
            proposed.write_bytes(text.encode("utf-8"))
            candidate[name]=digest(proposed.read_bytes())
            live=confined(self.repo,name)
            if live.exists():
                original=confined(directory/"original",name)
                original.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(live,original)
        plan={"update_id":uid,"created_at":now(),"status":"PREPARED","reason":reason[:16000],
              "version":changes["VERSION"].strip(),"base":base,"candidate":candidate}
        if self.policy().get("enabled"):
            plan["worker_id"]=worker_id
            plan["feedback_ids"]=[x["id"] for x in self.list_feedback_items() if x["worker"]==worker_id and x["state"]=="PROCESSING"]
            plan["git_base"]=self.git("rev-parse","HEAD").stdout.strip()
        write_json(directory/"plan.json",plan)
        with self.db() as db:
            db.execute("INSERT INTO proposals(id,binding) VALUES(?,?)",(uid,plan_binding(plan)))
        return {"update_id":uid,"directory":str(directory),"status":"PREPARED","files":list(changes)}
    def check_update(self,uid):
        directory=self.update_dir(uid)
        plan=read_json(confined(directory,"plan.json"))
        if plan.get("update_id")!=uid: raise ValueError("Invalid update plan")
        with self.db() as db:
            record=db.execute("SELECT binding FROM proposals WHERE id=?",(uid,)).fetchone()
        if not record or record[0]!=plan_binding(plan): raise ValueError("Update plan changed")
        for name,expected in plan["candidate"].items():
            allowed_update_path(name)
            if digest(confined(directory/"proposed",name).read_bytes())!=expected:
                raise ValueError("Proposed files changed; prepare a new update")
        if fingerprint(self.repo)!=plan["base"]:
            raise ValueError("Source changed since preparation; prepare a new update")
        return directory,plan
    def validate_update(self,uid,worker_id=None):
        self.require_maintenance(worker_id)
        directory,plan=self.check_update(uid)
        if plan.get("worker_id")!=worker_id:raise ValueError("Proposal belongs to another worker")
        if plan["status"]=="APPLIED": raise ValueError("Update already applied")
        validation_id="validation_"+uuid.uuid4().hex
        work=directory/validation_id
        snapshot=work/"source"
        snapshot.mkdir(parents=True)
        for name,p in source_files(self.repo).items():
            out=confined(snapshot,name); out.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(p,out)
        for name in plan["candidate"]:
            out=confined(snapshot,name); out.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(confined(directory/"proposed",name),out)
        commands=[
            [sys.executable,"-B",str(snapshot/"tests"/"static_validate.py")],
            [sys.executable,"-B","-m","unittest","discover","-s",str(snapshot/"tests"),"-p","test_*.py"],
        ]
        from feedback_pipeline import find_blender,redact
        for name in ("blender_feedback_test.py","blender_smoke_test.py"):
            test=snapshot/"tests"/name
            if test.is_file():
                expression="import sys,runpy; sys.dont_write_bytecode=True; runpy.run_path("+repr(str(test))+",run_name='__main__')"
                commands.append([find_blender(),"--background","--factory-startup","--python-exit-code","1","--python-expr",expression])
        env=os.environ.copy()
        tmp=work/"temp"; tmp.mkdir()
        env.update({"PYTHONDONTWRITEBYTECODE":"1","TEMP":str(tmp),"TMP":str(tmp),"BLENDER_BRIDGE_VALIDATION":"1"})
        results=[]
        for index,command in enumerate(commands):
            try:
                completed=subprocess.run(sandbox_command(snapshot,tmp,command),cwd=snapshot,env=env,stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,encoding="utf-8",errors="replace",timeout=180)
                output=redact(completed.stdout)
                result={"command":command,"exit_code":completed.returncode}
            except (OSError,subprocess.TimeoutExpired) as exc:
                output=redact(str(exc)); result={"command":command,"exit_code":-1}
            (work/(str(index)+".log")).write_text(output,encoding="utf-8")
            results.append(result)
            if result["exit_code"]!=0: break
        passed=len(results)==len(commands) and all(x["exit_code"]==0 for x in results)
        # Both source and candidate must still match the reviewed input.
        self.check_update(uid)
        plan.update({"status":"VALIDATED" if passed else "REJECTED","validation_id":validation_id,
                     "validated_at":now(),"validation":results})
        write_json(directory/"plan.json",plan)
        with self.db() as db:
            db.execute("UPDATE proposals SET validated=? WHERE id=? AND binding=?",(int(passed),uid,plan_binding(plan)))
        return {"update_id":uid,"status":plan["status"],"logs":str(work),"checks":results}
    def apply_update(self,uid,worker_id=None):
        self.require_maintenance(worker_id)
        plan=read_json(self.update_dir(uid)/"plan.json")
        if plan.get("worker_id")!=worker_id:raise ValueError("Proposal belongs to another worker")
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            result=self._apply_locked(uid,db)
        if self.policy().get("auto_publish"):
            try:result["publication"]=self.publish_update(uid,worker_id=worker_id)
            except Exception as exc:
                from feedback_pipeline import redact
                error=redact(str(exc))
                with self.db() as db:
                    db.execute("INSERT OR REPLACE INTO publications VALUES(?,?,?,?,?)",(uid,"PENDING",None,error,now()))
                result["publication"]={"status":"PENDING","error":error}
        return result
    def _apply_locked(self,uid,db):
        directory,plan=self.check_update(uid)
        authorization=db.execute("SELECT binding,validated FROM proposals WHERE id=?",(uid,)).fetchone()
        if plan["status"]!="VALIDATED" or not authorization or authorization!=(plan_binding(plan),1):
            raise ValueError("Only validated updates can be applied")
        # Verify all originals against the preparation snapshot before any write.
        for name in plan["candidate"]:
            original=directory/"original"/relative_path(name)
            expected=plan["base"].get(name)
            if expected and (not original.is_file() or digest(original.read_bytes())!=expected):
                raise ValueError("Backup changed")
        applied=[]
        previous_plan=dict(plan)
        try:
            for name in plan["candidate"]:
                target=confined(self.repo,name)
                target.parent.mkdir(parents=True,exist_ok=True)
                temporary=target.with_name(target.name+"."+uuid.uuid4().hex+".bridge-tmp")
                shutil.copyfile(confined(directory/"proposed",name),temporary)
                os.replace(temporary,target)
                applied.append(name)
            plan.update({"status":"APPLIED","applied_at":now()})
            write_json(directory/"plan.json",plan)
            db.execute("INSERT INTO updates VALUES(?,?,?)",(uid,plan["version"],now()))
            db.commit()
        except Exception:
            for name in reversed(applied):
                target=confined(self.repo,name)
                old=directory/"original"/relative_path(name)
                if old.is_file(): shutil.copyfile(old,target)
                elif target.exists(): target.unlink()  # Only a new file created by this transaction.
            db.rollback()
            write_json(directory/"plan.json",previous_plan)
            raise
        return {"update_id":uid,"status":"APPLIED","version":plan["version"],
                "backup":str(directory/"original"),"push_performed":False}
