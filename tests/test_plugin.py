import subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from install import PATHS
class PluginTests(unittest.TestCase):
    def run_install(self, platform, project):
        return subprocess.run([sys.executable,str(ROOT/'scripts/install.py'),platform,'--project',str(project)],capture_output=True,text=True)
    def test_validate(self): validate()
    def test_platforms(self):
        for platform,path in PATHS.items():
            with self.subTest(platform=platform), tempfile.TemporaryDirectory() as d:
                project=Path(d); result=self.run_install(platform,project)
                self.assertEqual(result.returncode,0,result.stderr)
                dst=project/path
                for f in (ROOT/'skills').rglob('*.md'):
                    self.assertEqual((dst/f.relative_to(ROOT/'skills')).read_bytes(),f.read_bytes())
                marker=dst/'hunt/SKILL.md'; marker.write_text('local edit')
                self.assertEqual(self.run_install(platform,project).returncode,0)
                self.assertEqual(marker.read_text(),'local edit')
    def test_missing_project(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertNotEqual(self.run_install('claude',Path(d)/'missing').returncode,0)
    def test_escape(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as outside:
            (Path(d)/'.claude').symlink_to(outside,target_is_directory=True)
            self.assertNotEqual(self.run_install('claude',d).returncode,0)
            self.assertEqual(list(Path(outside).iterdir()),[])
if __name__=='__main__': unittest.main()
