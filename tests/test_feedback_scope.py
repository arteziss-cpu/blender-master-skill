"""Configured modeling scope must override historical run ownership."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from skill_bridge.store import Bridge

class FeedbackScopeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        repo=self.root/"repo";repo.mkdir()
        (repo/"VERSION").write_text("1.3.1")
        self.b=Bridge(repo,self.root/"feedback")
        with self.b.db() as db:
            db.execute("INSERT INTO runs(id,status,review_state,at,owner_session) VALUES(?,?,?,?,?)",
                       ("historic_game","COMPLETED","REVIEWED","2026-12-05","game"))
    def tearDown(self):self.tmp.cleanup()
    def test_explicit_scope_excludes_historical_game_owner(self):
        self.b.write_policy({"enabled":True,"modeling_sessions":["model"]})
        self.assertFalse(self.b.modeling_session("game"))
        self.assertTrue(self.b.modeling_session("model"))
        with self.assertRaises(ValueError):self.b.record_feedback("game","turn","UI mismatch")
        self.assertEqual(self.b.list_feedback_items(),[])
    def test_explicit_empty_scope_disables_capture(self):
        self.b.write_policy({"enabled":True,"modeling_sessions":[]})
        self.assertFalse(self.b.modeling_session("game"))
    def test_missing_scope_retains_legacy_owner_discovery(self):
        self.b.write_policy({"enabled":True})
        self.assertTrue(self.b.modeling_session("game"))
        self.assertFalse(self.b.modeling_session("unknown"))
    def test_malformed_scope_fails_closed(self):
        self.b.write_policy({"enabled":True,"modeling_sessions":"game"})
        self.assertFalse(self.b.modeling_session("game"))
    def test_malformed_scope_entries_fail_closed(self):
        for scope in ([None],['model',None],['model',''],['model',' bad'],['model',3],['model',{}]):
            with self.subTest(scope=scope):
                self.b.write_policy({'enabled':True,'modeling_sessions':scope})
                self.assertFalse(self.b.modeling_session('model'))
                self.assertFalse(self.b.modeling_session(None))
    def test_unregistered_game_prompt_does_not_enter_improvement_loop(self):
        self.b.write_policy({"enabled":True,"modeling_sessions":["model"]})
        out=self.b.record_hook({"hook_event_name":"UserPromptSubmit","cwd":str(self.b.repo),
                                "session_id":"game","turn_id":"ui","prompt":"Match flat UI reference"})
        self.assertEqual(self.b.list_feedback_items(),[])
        self.assertNotIn("Codex owns Skill improvement",json.dumps(out))
if __name__=="__main__":unittest.main()
