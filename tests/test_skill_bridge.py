"""Bridge contracts using real temp files, subprocesses and isolated toy repositories."""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"scripts"))
from skill_bridge.store import Bridge

class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.base = Path(self.temp.name)
        self.repo = self.base/"repo"
        self.repo.mkdir()
        (self.repo/"VERSION").write_text("1.0.0\n")
        (self.repo/"SKILL.md").write_text("# Original\n")
        (self.repo/"CHANGELOG.md").write_text("# Changes\n")
        (self.repo/"scripts").mkdir()
        (self.repo/"tests").mkdir()
        (self.repo/"tests"/"static_validate.py").write_text("print('STATIC: PASS')\n")
        (self.repo/"tests"/"test_basic.py").write_text("import unittest\nclass TestBasic(unittest.TestCase):\n def test_ok(self): self.assertTrue(True)\n")
        self.feedback = self.base/"feedback"
        self.bridge = Bridge(self.repo, self.feedback)
    def tearDown(self):
        try:
            self.temp.cleanup()
        except PermissionError:
            # Windows antivirus may create an inaccessible _avg_ cache in sandbox TEMP.
            self.temp._finalizer.detach()
    def run_fixture(self, run_id="20261205T120000Z_test"):
        p=self.feedback/"runs"/run_id
        p.mkdir(parents=True)
        (p/"manifest.json").write_text(json.dumps({"run_id":run_id,"status":"COMPLETED",
            "metadata":{"asset":"test","git_commit":"abc","codex_session_id":"s"},"qa":"PASS"}))
        (p/"qa_report.json").write_text('{"status":"PASS","error_count":0}')
        (p/"summary.md").write_text('password="private phrase with spaces"')
        return run_id
    def changes(self, **extra):
        result={"VERSION":"1.0.1\n","CHANGELOG.md":"# Changes\nFixed tests\n",
                "SKILL.md":"# Improved\n"}
        result.update(extra)
        return result
    def test_sync_is_idempotent_and_review_is_persisted(self):
        rid=self.run_fixture()
        self.bridge.sync_runs()
        self.bridge.sync_runs()
        self.assertEqual(len(self.bridge.list_runs(pending_only=True)),1)
        result=self.bridge.submit_review(rid,{"summary":"reviewed","findings":[],
              "visual_reviewed":False,"scores":{"geometry":None}})
        self.assertTrue(Path(result["path"]).is_file())
        self.assertEqual(self.bridge.list_runs(pending_only=True),[])
        self.assertEqual(json.loads((self.feedback/"runs"/rid/"manifest.json").read_text())["status"],"COMPLETED")
    def test_review_before_discovery_is_not_queued_again(self):
        rid=self.run_fixture()
        self.bridge.submit_review(rid,{"summary":"done","findings":[]})
        self.assertEqual(self.bridge.list_runs(pending_only=True),[])
    def test_skill_read_rejects_configuration_and_returns_hash(self):
        self.assertEqual(self.bridge.read_skill_file("SKILL.md")["text"],"# Original\n")
        with self.assertRaises(ValueError):
            self.bridge.read_skill_file(".codex/config.toml")
    def test_scorecard_rejects_out_of_range_and_boolean_scores(self):
        rid=self.run_fixture()
        for score in (-1,6,True):
            with self.assertRaises(ValueError):
                self.bridge.submit_review(rid,{"summary":"x","findings":[],"scores":{"geometry":score}})
    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Nested sandbox integration is verified by the host suite")
    def test_concurrent_updates_cannot_both_apply(self):
        from concurrent.futures import ThreadPoolExecutor
        a=self.bridge.prepare_update(self.changes(),"a")
        b=self.bridge.prepare_update(self.changes(),"b")
        self.bridge.validate_update(a["update_id"])
        self.bridge.validate_update(b["update_id"])
        def apply(uid):
            try:
                return self.bridge.apply_update(uid)["status"]
            except ValueError:
                return "CONFLICT"
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes=list(pool.map(apply,[a["update_id"],b["update_id"]]))
        self.assertEqual(sorted(outcomes),["APPLIED","CONFLICT"])

    def test_report_read_redacts_and_rejects_traversal(self):
        rid=self.run_fixture()
        self.assertNotIn("private phrase",self.bridge.read_run_file(rid,"summary.md")["text"])
        for bad in ("../VERSION","artifacts/../../outside","C:/Windows/win.ini","a\\..\\x"):
            with self.assertRaises(ValueError):
                self.bridge.read_run_file(rid,bad)
    def test_hook_ignores_other_cwd_and_deduplicates(self):
        payload={"hook_event_name":"Stop","session_id":"s","turn_id":"t","cwd":str(self.repo),
                 "last_assistant_message":"token=ghp_"+"A"*36}
        self.bridge.record_hook(payload)
        self.bridge.record_hook(payload)
        self.assertEqual(self.bridge.status()["task_events"],1)
        self.bridge.record_hook({**payload,"cwd":str(self.base/"unrelated"),"turn_id":"other"})
        self.assertEqual(self.bridge.status()["task_events"],1)
    def test_stop_requests_review_once_and_not_recursively(self):
        rid=self.run_fixture()
        event={"hook_event_name":"Stop","session_id":"s","turn_id":"t","cwd":str(self.repo)}
        first=self.bridge.record_hook(event)
        self.assertEqual(first.get("decision"),"block")
        self.assertIn(rid,first["reason"])
        self.assertNotEqual(self.bridge.record_hook({**event,"stop_hook_active":True}).get("decision"),"block")
    def test_stop_does_not_request_another_chats_model_review(self):
        self.run_fixture()
        event={"hook_event_name":"Stop","session_id":"unrelated","turn_id":"t","cwd":str(self.repo)}
        self.assertNotEqual(self.bridge.record_hook(event).get("decision"),"block")
        self.assertEqual(self.bridge.list_runs(pending_only=True)[0]["review_state"],"PENDING")

    def test_update_requires_version_and_changelog(self):
        with self.assertRaises(ValueError):
            self.bridge.prepare_update({"SKILL.md":"# X"},"reason")
    def test_update_rejects_unsafe_paths(self):
        for bad in ("../x",".git/config",".codex/hooks.json","scripts/skill_bridge/store.py",
                    "C:/x","references/../../x","tests\\..\\x","scripts/NUL.py","scripts/BRIDGE_server.py","scripts/bridge~1.py"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.bridge.prepare_update(self.changes(**{bad:"bad"}),"reason")
    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Nested sandbox integration is verified by the host suite")
    def test_validation_then_apply_preserves_backup(self):
        update=self.bridge.prepare_update(self.changes(),"fix")
        self.assertEqual((self.repo/"VERSION").read_text(),"1.0.0\n")
        validation=self.bridge.validate_update(update["update_id"])
        self.assertEqual(validation["status"],"VALIDATED",validation)
        result=self.bridge.apply_update(update["update_id"])
        self.assertEqual(result["status"],"APPLIED")
        self.assertEqual((self.repo/"SKILL.md").read_text(),"# Improved\n")
        self.assertEqual((Path(update["directory"])/"original"/"SKILL.md").read_text(),"# Original\n")
        self.assertIn("1.0.1",self.bridge.status()["version"])
    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Nested sandbox integration is verified by the host suite")
    def test_failed_validation_cannot_apply(self):
        change=self.changes(**{"tests/test_basic.py":"raise RuntimeError('broken test')\n"})
        update=self.bridge.prepare_update(change,"bad")
        self.assertEqual(self.bridge.validate_update(update["update_id"])["status"],"REJECTED")
        with self.assertRaises(ValueError): self.bridge.apply_update(update["update_id"])
        self.assertEqual((self.repo/"VERSION").read_text(),"1.0.0\n")
    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Nested sandbox integration is verified by the host suite")
    def test_stale_source_cannot_apply(self):
        update=self.bridge.prepare_update(self.changes(),"fix")
        self.bridge.validate_update(update["update_id"])
        (self.repo/"SKILL.md").write_text("# Another developer\n")
        with self.assertRaises(ValueError): self.bridge.apply_update(update["update_id"])
        self.assertEqual((self.repo/"SKILL.md").read_text(),"# Another developer\n")
    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Nested sandbox integration is verified by the host suite")
    def test_tampered_candidate_cannot_apply(self):
        update=self.bridge.prepare_update(self.changes(),"fix")
        self.bridge.validate_update(update["update_id"])
        (Path(update["directory"])/"proposed"/"SKILL.md").write_text("# Tampered\n")
        with self.assertRaises(ValueError): self.bridge.apply_update(update["update_id"])

    def test_forged_validation_state_cannot_apply(self):
        update=self.bridge.prepare_update(self.changes(),"forgery")
        p=Path(update["directory"])/"plan.json"
        plan=json.loads(p.read_text(encoding="utf-8")); plan["status"]="VALIDATED"
        p.write_text(json.dumps(plan),encoding="utf-8")
        with self.assertRaises(ValueError): self.bridge.apply_update(update["update_id"])
        self.assertEqual((self.repo/"SKILL.md").read_text(),"# Original\n")

    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Host-only sandbox boundary probe")
    def test_proposed_test_cannot_write_live_skill(self):
        bad="from pathlib import Path\nprint('BOUNDARY_PROBE_STARTED',flush=True)\nPath("+repr(str(self.repo/"SKILL.md"))+").write_text('OVERWRITTEN')\nraise RuntimeError('bad')\n"
        update=self.bridge.prepare_update(self.changes(**{"tests/test_bad.py":bad}),"boundary")
        result=self.bridge.validate_update(update["update_id"])
        self.assertEqual(result["status"],"REJECTED")
        logs="\n".join(p.read_text(encoding="utf-8") for p in Path(result["logs"]).glob("*.log"))
        self.assertIn("BOUNDARY_PROBE_STARTED",logs)
        self.assertIn("PermissionError",logs)
        self.assertEqual((self.repo/"SKILL.md").read_text(),"# Original\n")

    @unittest.skipIf(os.environ.get("BLENDER_BRIDGE_VALIDATION"),"Host-only finalization fault injection")
    def test_finalization_failure_rolls_back_live_files(self):
        from unittest.mock import patch
        import skill_bridge.updates as updates
        update=self.bridge.prepare_update(self.changes(),"rollback")
        self.bridge.validate_update(update["update_id"])
        real=updates.write_json
        def fail_once(path,data):
            if data.get("status")=="APPLIED": raise OSError("injected disk failure")
            return real(path,data)
        with patch.object(updates,"write_json",side_effect=fail_once), self.assertRaises(OSError):
            self.bridge.apply_update(update["update_id"])
        self.assertEqual((self.repo/"SKILL.md").read_text(),"# Original\n")
        self.assertEqual(self.bridge.status()["applied_updates"],0)

class ProtocolTests(unittest.TestCase):
    def test_review_schema_exposes_severity_and_evidence_types(self):
        import bridge_server
        tool=next(t for t in bridge_server.TOOLS if t[0]=="submit_model_review")
        finding=tool[2]["properties"]["review"]["properties"]["findings"]["items"]
        self.assertEqual(finding["properties"]["severity"]["enum"],["blocker","major","minor","info"])
        self.assertEqual(finding["properties"]["evidence"]["type"],"string")

    def test_update_tool_parameter_names_match_public_schema(self):
        import bridge_server
        from unittest.mock import Mock
        bridge=Mock()
        bridge.validate_update.return_value={"status":"VALIDATED"}
        bridge.apply_update.return_value={"status":"APPLIED"}
        for name in ("validate_skill_update","apply_skill_update"):
            result=bridge_server.tool_call(bridge,name,{"update_id":"update_test"})
            self.assertNotIn("isError",result)
        bridge.validate_update.assert_called_once_with("update_test")
        bridge.apply_update.assert_called_once_with("update_test")

    def test_real_stdio_server(self):
        with tempfile.TemporaryDirectory() as t:
            messages=[
              {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1"}}},
              {"jsonrpc":"2.0","method":"notifications/initialized"},
              {"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}},
              {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"bridge_status","arguments":{}}},
            ]
            p=subprocess.run([sys.executable,"-B",str(ROOT/"scripts"/"bridge_server.py"),
                              "--repo",str(ROOT),"--feedback",t],
                              input="".join(json.dumps(x)+"\n" for x in messages),text=True,
                              capture_output=True,timeout=20)
            self.assertEqual(p.returncode,0,p.stderr)
            replies=[json.loads(x) for x in p.stdout.splitlines()]
            self.assertEqual([r["id"] for r in replies],[1,2,3])
            self.assertEqual(replies[0]["result"]["serverInfo"]["name"],"blender-feedback-bridge")
            self.assertIn("apply_skill_update",[x["name"] for x in replies[1]["result"]["tools"]])
            status=json.loads(replies[2]["result"]["content"][0]["text"])
            self.assertIn("version",status)
    def test_utf8_hook_cyrillic_scope_is_recorded(self):
        with tempfile.TemporaryDirectory() as t:
            scope=Path(t)/"Игра"; scope.mkdir()
            event={"hook_event_name":"Stop","cwd":str(scope),"session_id":"utf8","turn_id":"one"}
            env=os.environ.copy(); env.pop("BLENDER_BRIDGE_VALIDATION",None)
            p=subprocess.run([sys.executable,"-B",str(ROOT/"scripts"/"bridge_hook.py"),
                "--repo",str(ROOT),"--scope",str(scope),"--feedback",t],
                input=json.dumps(event,ensure_ascii=False).encode("utf-8"),capture_output=True,env=env,timeout=15)
            self.assertEqual(p.returncode,0,p.stderr)
            self.assertEqual(Bridge(ROOT,t).status()["task_events"],1)

    def test_utf8_proposal_preserves_cyrillic(self):
        with tempfile.TemporaryDirectory() as t:
            repo=Path(t)/"repo"; repo.mkdir(); (repo/"VERSION").write_text("1.0.0")
            request={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"prepare_skill_update",
              "arguments":{"reason":"UTF-8", "changes":{"VERSION":"1.0.1", "CHANGELOG.md":"Привет"}}}}
            p=subprocess.run([sys.executable,"-B",str(ROOT/"scripts"/"bridge_server.py"),"--repo",str(repo),"--feedback",str(Path(t)/"feedback")],
              input=(json.dumps(request,ensure_ascii=False)+"\n").encode("utf-8"),capture_output=True,timeout=15)
            response=json.loads(p.stdout.decode("utf-8"))
            self.assertFalse(response["result"].get("isError"),response)
            result=json.loads(response["result"]["content"][0]["text"])
            self.assertEqual((Path(result["directory"])/"proposed"/"CHANGELOG.md").read_text(encoding="utf-8"),"Привет")

    def test_hook_entrypoint_returns_only_json(self):
        with tempfile.TemporaryDirectory() as t:
            event={"hook_event_name":"Stop","cwd":str(ROOT),"session_id":"probe","turn_id":"one"}
            p=subprocess.run([sys.executable,"-B",str(ROOT/"scripts"/"bridge_hook.py"),
                              "--repo",str(ROOT),"--feedback",t],input=json.dumps(event),
                              text=True,capture_output=True,timeout=10)
            self.assertEqual(p.returncode,0,p.stderr)
            self.assertIsInstance(json.loads(p.stdout),dict)

class InstallationTests(unittest.TestCase):
    def test_hook_install_preserves_existing_handlers_and_is_idempotent(self):
        from bridge_install import install_hooks
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"hooks.json"
            original={"hooks":{"Stop":[{"hooks":[{"type":"command","command":"existing logger"}]}]}}
            p.write_text(json.dumps(original))
            result=install_hooks(p,ROOT,Path(t)/"feedback")
            merged=json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(merged["hooks"]["Stop"][0],original["hooks"]["Stop"][0])
            self.assertEqual(len(merged["hooks"]["Stop"]),2)
            self.assertEqual(json.loads(Path(result["backup"]).read_text()),original)
            self.assertFalse(install_hooks(p,ROOT,Path(t)/"feedback")["changed"])

if __name__=="__main__":
    unittest.main()
