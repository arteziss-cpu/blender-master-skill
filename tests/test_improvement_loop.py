"""Real feedback ownership, lease and Git publication contracts."""
from pathlib import Path
import json,os,subprocess,sys,tempfile,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from skill_bridge.store import Bridge

class ImprovementTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.base=Path(self.tmp.name);self.repo=self.base/"repo";self.repo.mkdir()
        (self.repo/"VERSION").write_text("1.0.0\n")
        (self.repo/"SKILL.md").write_text("# Original\n")
        self.b=Bridge(self.repo,self.base/"feedback")
        self.b.write_policy({"enabled":True,"modeling_sessions":["model"],"auto_publish":False})
    def tearDown(self):
        try:self.tmp.cleanup()
        except PermissionError:self.tmp._finalizer.detach()
    def test_prompt_capture_is_deduplicated_and_does_not_use_other_chats_run(self):
        self.b.record_hook({"hook_event_name":"UserPromptSubmit","cwd":str(self.repo),"session_id":"model","turn_id":"t","prompt":"Стало хуже; token=private"})
        self.b.record_hook({"hook_event_name":"UserPromptSubmit","cwd":str(self.repo),"session_id":"model","turn_id":"t","prompt":"Стало хуже; token=private"})
        items=self.b.list_feedback_items()
        self.assertEqual(len(items),1);self.assertIsNone(items[0]["run_id"])
        self.assertNotIn("private",items[0]["text"])
        self.b.record_hook({"hook_event_name":"UserPromptSubmit","cwd":str(self.repo),"session_id":"other","prompt":"unrelated"})
        self.assertEqual(len(self.b.list_feedback_items()),1)
    def test_claim_has_one_global_owner(self):
        self.b.record_feedback("model","m1","worse")
        a=self.b.claim_feedback_items("worker_a");self.assertEqual(len(a),1)
        self.assertEqual(self.b.claim_feedback_items("worker_b"),[])
    def test_resolution_cannot_claim_a_fix_without_published_update(self):
        item=self.b.record_feedback("model","m1","worse")
        self.b.claim_feedback_items("worker")
        with self.assertRaises(ValueError):
            self.b.resolve_feedback_item(item["id"],"worker","UPDATED","fixed",None)
        self.assertEqual(self.b.list_feedback_items()[0]["state"],"PROCESSING")
    def test_non_code_decision_is_persisted_without_inventing_fix(self):
        item=self.b.record_feedback("model","m1","не меняй пока")
        self.b.claim_feedback_items("worker")
        self.b.resolve_feedback_item(item["id"],"worker","DEFERRED","User requested no changes",None)
        self.assertEqual(self.b.list_feedback_items(include_resolved=True)[0]["state"],"DEFERRED")
    def test_external_reports_import_without_rewriting_source(self):
        local=self.base/"models"/"asset"/"feedback_runs"/"runs"/"external_1";local.mkdir(parents=True)
        original={"run_id":"external_1","status":"COMPLETED","metadata":{"asset":"Hero","codex_session_id":None}}
        (local/"manifest.json").write_text(json.dumps(original))
        (local/"errors.json").write_text("[]")
        self.b.write_policy({"enabled":True,"modeling_sessions":["model"],"source_roots":[{"path":str(self.base/"models"),"session_id":"model"}]})
        self.b.sync_runs()
        self.assertEqual(self.b.list_runs()[0]["run_id"],"external_1")
        self.assertEqual(json.loads((local/"manifest.json").read_text()),original)
        item=self.b.record_feedback("model","m1","worse")
        self.assertEqual(item["run_id"],"external_1")
    def test_stop_requests_skill_improvement_not_just_read_only_review(self):
        self.b.record_feedback("model","m1","worse")
        result=self.b.record_hook({"hook_event_name":"Stop","cwd":str(self.repo),"session_id":"model"})
        self.assertEqual(result.get("decision"),"block")
        self.assertIn("claim_feedback_items",result["reason"])
        self.assertIn("publish",result["reason"].lower())
        self.assertNotEqual(self.b.record_hook({"hook_event_name":"Stop","cwd":str(self.repo),"session_id":"model","stop_hook_active":True}).get("decision"),"block")

@unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Real Git publication integration is verified by the host suite")
class PublicationTests(ImprovementTests):
    def setUp(self):
        super().setUp()
        self.remote=self.base/"remote.git"
        self.git("init","--bare",str(self.remote),cwd=self.base)
        self.git("init","-b","integration/feedback-pipeline")
        self.git("config","user.name","Bridge Test");self.git("config","user.email","bridge@example.invalid")
        self.git("add","--","SKILL.md","VERSION");self.git("commit","-m","initial")
        self.git("remote","add","origin",str(self.remote));self.git("push","-u","origin","HEAD")
        self.b.write_policy({"enabled":True,"auto_publish":True,"remote":"origin","branch":"integration/feedback-pipeline","expected_origin":str(self.remote),"modeling_sessions":["model"]})
    def git(self,*args,cwd=None):
        return subprocess.check_output(["git","-c","core.autocrlf=false","-C",str(cwd or self.repo),*args],stderr=subprocess.STDOUT,text=True).strip()
    def applied(self):
        # Publication tests pin an actual applied proposal/authorization in the toy repo;
        # sandboxed validation itself is covered by test_skill_bridge.
        from skill_bridge.common import write_json,now
        if not self.b.list_feedback_items():self.b.record_feedback("model","fixture","test complaint")
        self.b.claim_feedback_items("worker")
        update=self.b.prepare_update({"VERSION":"1.0.1\n","CHANGELOG.md":"# Fix\n","SKILL.md":"# Better\n"},"fix",worker_id="worker")
        uid=update["update_id"];p=Path(update["directory"])/"plan.json";plan=json.loads(p.read_text())
        for name in plan["candidate"]:
            (self.repo/name).parent.mkdir(parents=True,exist_ok=True)
            (self.repo/name).write_bytes((Path(update["directory"])/"proposed"/name).read_bytes())
        plan["status"]="APPLIED";write_json(p,plan)
        with self.b.db() as db:db.execute("INSERT INTO updates VALUES(?,?,?)",(uid,"1.0.1",now()))
        return uid
    def test_published_commit_contains_sources_feedback_and_is_idempotent(self):
        self.b.record_feedback("model","message","looks worse")
        uid=self.applied();result=self.b.publish_update(uid,worker_id="worker")
        self.assertEqual(result["status"],"PUBLISHED",result)
        head=self.git("rev-parse","HEAD")
        self.assertEqual(self.git("ls-remote","origin","refs/heads/integration/feedback-pipeline").split()[0],head)
        self.assertIn("looks worse",self.git("show","HEAD:feedback/remarks/"+self.b.list_feedback_items()[0]["id"]+".json"))
        self.assertEqual(self.b.publish_update(uid,worker_id="worker")["commit"],head)
        self.assertEqual(self.git("rev-parse","HEAD"),head)
    def test_unrelated_edits_are_not_committed(self):
        uid=self.applied();(self.repo/"unrelated.py").write_text("private = True")
        with self.assertRaises(ValueError):self.b.publish_update(uid,worker_id="worker")
        self.assertEqual(self.git("rev-list","--count","HEAD"),"1")
    def test_staged_foreign_changes_are_preserved(self):
        uid=self.applied();(self.repo/"other.md").write_text("other")
        self.git("add","other.md")
        with self.assertRaises(ValueError):self.b.publish_update(uid,worker_id="worker")
        self.assertEqual(self.git("diff","--cached","--name-only"),"other.md")
    def test_final_updated_resolution_is_published_before_lease_release(self):
        uid=self.applied();self.b.publish_update(uid,worker_id="worker")
        item=self.b.list_feedback_items()[0]
        result=self.b.resolve_feedback_item(item["id"],"worker","UPDATED","lesson fixed",uid)
        self.assertEqual(result["status"],"PUBLISHED")
        saved=json.loads(self.git("show","HEAD:feedback/remarks/"+item["id"]+".json"))
        self.assertEqual(saved["state"],"UPDATED")
        with self.b.db() as db:self.assertIsNone(db.execute("SELECT worker FROM maintenance_lease").fetchone())
    def test_new_worker_recovers_publication_before_first_commit(self):
        from skill_bridge.common import now
        uid=self.applied()
        with self.b.db() as db:
            db.execute("INSERT INTO publications VALUES(?,?,?,?,?)",(uid,"PENDING",None,"offline",now()))
            db.execute("UPDATE maintenance_lease SET expires=0")
        self.b.claim_feedback_items("worker_b")
        self.assertEqual(self.b.publish_update(uid,worker_id="worker_b")["status"],"PUBLISHED")

    def test_clean_foreign_commit_is_not_pushed(self):
        (self.repo/"foreign.md").write_text("unrelated")
        self.git("add","foreign.md");self.git("commit","-m","foreign")
        uid=self.applied()
        with self.assertRaises(ValueError):self.b.publish_update(uid,worker_id="worker")
        self.assertEqual(self.git("rev-list","--count","origin/integration/feedback-pipeline"),"1")
    def test_old_published_update_cannot_resolve_new_remark(self):
        uid=self.applied();self.b.publish_update(uid,worker_id="worker")
        item=self.b.record_feedback("model","new","a different new problem")
        self.b.claim_feedback_items("worker")
        with self.assertRaises(ValueError):self.b.resolve_feedback_item(item["id"],"worker","UPDATED","fixed",uid)
    def test_another_worker_cannot_prepare_while_lease_is_held(self):
        self.b.record_feedback("model","a","problem");self.b.claim_feedback_items("worker_a")
        with self.assertRaises(ValueError):self.b.prepare_update({"VERSION":"1.0.1","CHANGELOG.md":"x"},"x",worker_id="worker_b")
    def test_ancestor_publication_acknowledged_after_live_files_change(self):
        uid=self.applied();hook=self.remote/"hooks"/"pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        self.assertEqual(self.b.publish_update(uid,worker_id="worker")["status"],"PENDING")
        hook.write_text("#!/bin/sh\nexit 0\n")
        (self.repo/"VERSION").write_text("1.0.2\n")
        self.git("add","VERSION");self.git("commit","-m","later authorized release");self.git("push","origin","HEAD")
        self.assertEqual(self.b.publish_update(uid,worker_id="worker")["status"],"PUBLISHED")

    def test_push_failure_is_retryable_without_duplicate_commit(self):
        uid=self.applied()
        good=self.remote/"hooks"/"pre-receive"
        good.write_text("#!/bin/sh\nexit 1\n")
        result=self.b.publish_update(uid,worker_id="worker")
        self.assertEqual(result["status"],"PENDING")
        head=self.git("rev-parse","HEAD")
        good.write_text("#!/bin/sh\nexit 0\n")
        self.assertEqual(self.b.publish_update(uid,worker_id="worker")["status"],"PUBLISHED")
        self.assertEqual(self.git("rev-parse","HEAD"),head)

if __name__=="__main__":unittest.main()
