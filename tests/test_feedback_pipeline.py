"""Real subprocess tests for feedback persistence; no Blender required."""
import base64
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import feedback_pipeline as fp

SUCCESS = """import json, os
from pathlib import Path
p=Path(os.environ['FEEDBACK_RUN_DIR'])
(p/'qa_report.json').write_text(json.dumps({'status':'PASS','error_count':0,'warning_count':0}))
(p/'worker_result.json').write_text(json.dumps({'execution':'COMPLETED','blender_version':'test','qa':'PASS','export':'VERIFIED','renders':'GENERATED'}))
print('done')
"""

class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "feedback"
    def tearDown(self):
        self.temp.cleanup()
    def run_code(self, code, timeout=10, attachments=()):
        return fp.collect_run([sys.executable, "-c", code], self.root,
                              {"asset": "test", "git_commit": "abc"}, timeout, attachments)
    def manifest(self, path):
        return json.loads((path / "manifest.json").read_text(encoding="utf-8"))
    def test_success_persists_evidence_and_packet(self):
        p = self.run_code(SUCCESS)
        m = self.manifest(p)
        self.assertEqual(m["status"], "COMPLETED")
        self.assertEqual(m["visual_review"], "NOT_REVIEWED")
        self.assertEqual(m["godot_import"], "NOT_VERIFIED")
        self.assertIn("done", (p / "stdout.log").read_text())
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            self.assertIn("qa_report.json", z.namelist())
            self.assertIn("CHATGPT_REQUEST.md", z.namelist())
    def test_completed_run_is_registered_for_mcp_review(self):
        from skill_bridge.store import Bridge
        p=self.run_code(SUCCESS)
        pending=Bridge(ROOT,self.root).list_runs(pending_only=True)
        self.assertIn(p.name,[item["run_id"] for item in pending])
        self.assertEqual(self.manifest(p)["bridge"]["registration"],"QUEUED")
    def test_modeling_script_is_archived_with_content_hash(self):
        import hashlib
        script=Path(self.temp.name)/"build.py"
        script.write_text("print('reproducible generator')\n")
        p=fp.collect_run([sys.executable,"-c",SUCCESS],self.root,
                         {"job":{"script":str(script)}},10)
        evidence=self.manifest(p)["source_evidence"]["generator"]
        archived=p/evidence["path"]
        self.assertEqual(archived.read_bytes(),script.read_bytes())
        self.assertEqual(evidence["sha256"],hashlib.sha256(script.read_bytes()).hexdigest())

    def test_exit_zero_without_result_is_failure(self):
        p = self.run_code("print('not a completed modeling job')")
        self.assertEqual(self.manifest(p)["status"], "FAILED")
        self.assertTrue(json.loads((p / "errors.json").read_text()))
    def test_nonzero_exit_retains_traceback(self):
        p = self.run_code("raise RuntimeError('broken model')")
        self.assertEqual(self.manifest(p)["status"], "FAILED")
        self.assertIn("broken model", (p / "stderr.log").read_text())
    def test_timeout_still_finalizes(self):
        p = self.run_code("import time; print('start', flush=True); time.sleep(20)", timeout=0.2)
        self.assertEqual(self.manifest(p)["status"], "TIMED_OUT")
        self.assertIn("start", (p / "stdout.log").read_text())
        self.assertTrue((p / "chatgpt_packet.zip").is_file())
    def test_missing_executable_still_finalizes(self):
        p = fp.collect_run([str(self.root / "missing.exe")], self.root, {}, 5)
        self.assertEqual(self.manifest(p)["status"], "FAILED")
        self.assertTrue((p / "errors.json").is_file())
    def test_history_appends_and_runs_are_unique(self):
        p1 = self.run_code(SUCCESS)
        first = (self.root / "history.jsonl").read_bytes()
        p2 = self.run_code(SUCCESS)
        self.assertNotEqual(p1, p2)
        self.assertTrue((self.root / "history.jsonl").read_bytes().startswith(first))
        events = [json.loads(s) for s in (self.root / "history.jsonl").read_text().splitlines()]
        self.assertEqual([e["event"] for e in events], ["STARTED","FINISHED","STARTED","FINISHED"])
    def test_packet_redacts_tokens_and_excludes_source(self):
        code = SUCCESS + """\nprint('token=ghp_' + 'A'*36)
(p/'artifacts').mkdir(exist_ok=True)
(p/'artifacts'/'source.blend').write_bytes(b'private')
"""
        p = self.run_code(code)
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            self.assertNotIn("artifacts/source.blend", z.namelist())
            self.assertNotIn(b"ghp_" + b"A"*36, z.read("stdout.log"))
            self.assertIn(b"REDACTED", z.read("stdout.log"))
    def test_packet_redacts_nested_json_credentials(self):
        secret = "private password with spaces"
        p = fp.collect_run([sys.executable, "-c", SUCCESS], self.root,
                           {"job": {"profile": {"password": secret,
                                               "nested": [{"api_key": "sk-private-value"}]}}}, 10)
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            text = z.read("manifest.json").decode("utf-8")
            self.assertNotIn(secret, text)
            self.assertNotIn("sk-private-value", text)
            self.assertIn("REDACTED", text)
            json.loads(text)
        self.assertIn(secret, (p / "manifest.json").read_text())

    def test_packet_redacts_whole_quoted_passwords_in_logs(self):
        code = SUCCESS + "\nprint('INFO ' + json.dumps({'password': 'private password with spaces'}))"
        p = self.run_code(code)
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            text = z.read("stdout.log").decode("utf-8")
            self.assertNotIn("password with spaces", text)
            self.assertIn("REDACTED", text)
        self.assertNotIn("password with spaces", fp.redact('password="private password with spaces"'))

    def test_explicit_image_attachment_is_copied(self):
        image = Path(self.temp.name) / "screenshot.png"
        image.write_bytes(base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/l9sAAAAASUVORK5CYII="))
        p = self.run_code(SUCCESS, attachments=[image])
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            self.assertIn("previews/01_screenshot.png", z.namelist())
        self.assertTrue(image.is_file())
    def test_qa_failure_cannot_be_promoted_by_exit_zero(self):
        code = SUCCESS + "\n(p/'qa_report.json').write_text(json.dumps({'status':'FAIL','error_count':1}))"
        p = self.run_code(code)
        self.assertEqual(self.manifest(p)["status"], "FAILED")
    def test_unknown_qa_status_fails(self):
        code = SUCCESS + "\n(p/'qa_report.json').write_text(json.dumps({'status':'MAYBE'}))"
        self.assertEqual(self.manifest(self.run_code(code))["status"], "FAILED")
    def test_symlink_is_not_included_in_packet(self):
        if not hasattr(__import__('os'), 'symlink'):
            self.skipTest("no symlink support")
        p = self.run_code(SUCCESS)
        outside = Path(self.temp.name) / "private.png"
        outside.write_bytes(b"private")
        (p / "renders").mkdir(exist_ok=True)
        try:
            (p / "renders" / "leak.png").symlink_to(outside)
        except OSError:
            self.skipTest("symlink privilege unavailable")
        fp.make_packet(p)
        with zipfile.ZipFile(p / "chatgpt_packet.zip") as z:
            self.assertNotIn("renders/leak.png", z.namelist())

if __name__ == "__main__":
    unittest.main()
