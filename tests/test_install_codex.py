"""Exercise installer overwrite/path boundaries in isolated temporary folders."""
from pathlib import Path
import os,shutil,subprocess,tempfile,unittest

ROOT=Path(__file__).resolve().parents[1]
POWERSHELL=shutil.which('pwsh') or shutil.which('powershell')

@unittest.skipUnless(os.name=='nt' and POWERSHELL,'Windows PowerShell installer tests')
class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name)
        self.source=self.base/'source';self.source.mkdir()
        shutil.copy2(ROOT/'install_codex.ps1',self.source/'install_codex.ps1')
        (self.source/'SKILL.md').write_text('new skill',encoding='utf8')
        self.project=self.base/'project';self.project.mkdir()
        self.destination=self.project/'.agents/skills/blender-master'
    def tearDown(self):
        self.temp.cleanup()
    def run_install(self,script=None,project=None,force=False):
        cmd=[POWERSHELL,'-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',str(script or self.source/'install_codex.ps1'),'-Scope','project','-ProjectPath',str(project or self.project)]
        if force:cmd+=['-Force']
        return subprocess.run(cmd,capture_output=True,text=True,timeout=30)
    def test_new_install(self):
        result=self.run_install();self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual((self.destination/'SKILL.md').read_text(),'new skill')
    def test_existing_install_is_preserved_without_force(self):
        self.destination.mkdir(parents=True);(self.destination/'keep.txt').write_text('keep')
        result=self.run_install();self.assertNotEqual(result.returncode,0)
        self.assertEqual((self.destination/'keep.txt').read_text(),'keep')
    def test_force_updates_a_separate_plain_destination(self):
        self.destination.mkdir(parents=True);(self.destination/'old.txt').write_text('old')
        result=self.run_install(force=True);self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual((self.destination/'SKILL.md').read_text(),'new skill')
        self.assertFalse((self.destination/'old.txt').exists())
    def test_installed_script_cannot_delete_itself(self):
        self.assertEqual(self.run_install().returncode,0)
        result=self.run_install(script=self.destination/'install_codex.ps1',force=True)
        self.assertNotEqual(result.returncode,0)
        self.assertIn('must not overlap',result.stderr)
        self.assertTrue((self.destination/'install_codex.ps1').is_file())
        self.assertEqual((self.destination/'SKILL.md').read_text(),'new skill')
    def test_nested_destination_cannot_recurse_into_source(self):
        result=self.run_install(project=self.source,force=True)
        self.assertNotEqual(result.returncode,0)
        self.assertIn('must not overlap',result.stderr)
        self.assertFalse((self.source/'.agents').exists())
        self.assertTrue((self.source/'SKILL.md').is_file())
    def test_junction_destination_preserves_its_target(self):
        target=self.base/'target';target.mkdir();(target/'keep.txt').write_text('keep')
        self.destination.parent.mkdir(parents=True)
        script=self.base/'junction.ps1'
        script.write_text("param($LinkPath,$TargetPath)\nNew-Item -ItemType Junction -Path $LinkPath -Target $TargetPath | Out-Null\n",encoding='utf8')
        made=subprocess.run([POWERSHELL,'-NoProfile','-NonInteractive','-File',str(script),str(self.destination),str(target)],capture_output=True,text=True,timeout=30)
        if made.returncode:self.skipTest('Junction creation unavailable in this environment')
        result=self.run_install(force=True);self.assertNotEqual(result.returncode,0)
        self.assertIn('symbolic link or junction',result.stderr)
        self.assertEqual((target/'keep.txt').read_text(),'keep')

if __name__=='__main__':unittest.main()
