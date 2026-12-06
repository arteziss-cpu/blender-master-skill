"""Publish applied Skill files and scrubbed feedback; preserve foreign work."""
import subprocess
from pathlib import Path
from .common import read_json,write_json,digest,confined,now
from feedback_pipeline import redact_tree,redact

class PublishingMixin:
    def pending_publications(self):
        with self.db() as db:
            return [dict(zip(("update_id","error"),row)) for row in db.execute("SELECT id,error FROM publications WHERE status='PENDING'")]
    def git(self,*args,check=True):
        p=subprocess.run(["git","-C",str(self.repo),*args],capture_output=True,encoding="utf-8",errors="replace",timeout=90)
        if check and p.returncode:raise ValueError("Git "+args[0]+": "+redact(p.stderr or p.stdout)[-2000:])
        return p
    def publish_update(self,uid,worker_id=None):
        self.require_maintenance(worker_id)
        policy=self.policy()
        if not policy.get("auto_publish"):return {"status":"DISABLED","update_id":uid}
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            plan=read_json(confined(self.update_dir(uid),"plan.json"))
            if plan.get("status")!="APPLIED" or not db.execute("SELECT 1 FROM updates WHERE id=?",(uid,)).fetchone():
                raise ValueError("Publication requires an applied update")
            prior=db.execute("SELECT status,commit_sha FROM publications WHERE id=?",(uid,)).fetchone()
            branch=policy.get("branch","integration/feedback-pipeline");remote=policy.get("remote","origin")
            if self.git("remote","get-url",remote).stdout.strip()!=policy.get("expected_origin"):
                raise ValueError("Origin differs from authorized repository")
            if prior and prior[0]=="PENDING" and prior[1]:
                self.git("fetch",remote,branch)
                ref="refs/remotes/"+remote+"/"+branch
                if self.git("merge-base","--is-ancestor",prior[1],ref,check=False).returncode==0:
                    db.execute("UPDATE publications SET status='PUBLISHED',error=NULL,at=? WHERE id=?",(now(),uid))
                    return {"update_id":uid,"status":"PUBLISHED","commit":prior[1],"branch":branch,"error":None}
                self.git("push",remote,prior[1]+":refs/heads/"+branch)
                if self.git("merge-base","--is-ancestor",prior[1],self.git("ls-remote",remote,"refs/heads/"+branch).stdout.split()[0],check=False).returncode:
                    raise ValueError("Remote acknowledgement failed")
                db.execute("UPDATE publications SET status='PUBLISHED',error=NULL,at=? WHERE id=?",(now(),uid))
                return {"update_id":uid,"status":"PUBLISHED","commit":prior[1],"branch":branch,"error":None}
            # A current lease owner may recover publication of an already applied proposal.
            if any(digest(confined(self.repo,name).read_bytes())!=sha for name,sha in plan["candidate"].items()):
                raise ValueError("Applied files changed; publish the current validated update")
            branch=policy.get("branch","integration/feedback-pipeline");remote=policy.get("remote","origin")
            if self.git("branch","--show-current").stdout.strip()!=branch:raise ValueError("Wrong publication branch")
            if self.git("remote","get-url",remote).stdout.strip()!=policy.get("expected_origin"):
                raise ValueError("Origin differs from authorized repository")
            if self.git("diff","--cached","--name-only").stdout.strip():raise ValueError("Foreign staged changes; left untouched")
            report_files=[]
            for item in self.list_feedback_items(include_resolved=True):
                name="feedback/remarks/"+item["id"]+".json"
                write_json(confined(self.repo,name),redact_tree(item));report_files.append(name)
            for row in db.execute("SELECT id,run_id,path FROM reviews").fetchall():
                source=Path(row[2]);name="feedback/reviews/"+row[0]+".json"
                if source.is_file() and source.stat().st_size<256*1024:
                    write_json(confined(self.repo,name),redact_tree(read_json(source)));report_files.append(name)
            name="feedback/updates/"+uid+".json"
            write_json(confined(self.repo,name),{"update_id":uid,"version":plan["version"],"status":"APPLIED",
                "reason":redact(plan["reason"]),"files":plan["candidate"],"validation":plan.get("validation",[])})
            report_files.append(name);allowed=set(plan["candidate"])|set(report_files)
            changed=set(self.git("diff","--name-only","-z","HEAD").stdout.split("\0"))|set(self.git("ls-files","--others","--exclude-standard","-z").stdout.split("\0"))
            changed.discard("")
            if changed-allowed:raise ValueError("Unrelated working changes; deferred: "+", ".join(sorted(changed-allowed)[:8]))
            self.git("fetch",remote,branch)
            head=self.git("rev-parse","HEAD").stdout.strip()
            base=prior[1] if prior and prior[1] else plan.get("git_base")
            if head!=base:raise ValueError("Unrelated local commits; publication deferred")
            if self.git("rev-parse","refs/remotes/"+remote+"/"+branch).stdout.strip()!=head:
                raise ValueError("Remote and authorized base differ; no unpublished foreign commits or force push")
            if changed:
                self.git("add","--",*sorted(changed))
                staged=set(self.git("diff","--cached","--name-only","-z").stdout.split("\0"))-{""}
                if staged-allowed:raise ValueError("Unexpected staged changes")
                if staged:self.git("commit","-m","skill: "+plan["version"]+" feedback improvement")
            commit=self.git("rev-parse","HEAD").stdout.strip()
            try:
                self.git("push",remote,"HEAD:refs/heads/"+branch)
                if self.git("ls-remote",remote,"refs/heads/"+branch).stdout.split()[0]!=commit:
                    raise ValueError("Remote commit verification failed")
                status,error="PUBLISHED",None
            except (ValueError,OSError,subprocess.TimeoutExpired) as exc:
                status,error="PENDING",redact(str(exc))[:2000]
            db.execute("INSERT OR REPLACE INTO publications VALUES(?,?,?,?,?)",(uid,status,commit,error,now()))
            return {"update_id":uid,"status":status,"commit":commit,"branch":branch,"error":error}
