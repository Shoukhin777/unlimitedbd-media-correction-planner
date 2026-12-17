import copy,json,subprocess,sys,tempfile,unittest,shutil,os
from pathlib import Path
from core import audit
ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
class AuditTests(unittest.TestCase):
    def test_deterministic_no_mutation(self):
        obj=copy.deepcopy(EX); result=audit(obj)
        self.assertEqual(obj,EX);self.assertEqual(result,audit(obj))
    def test_cli_json(self):
        p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(ROOT/"example.json")],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout),audit(EX))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"invalid.json";path.write_text("[]")
            p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
    def test_merge(self):
        r=audit(EX);self.assertEqual(len(r["windows"]),2);self.assertEqual(r["windows"][0]["end_ms"],1800)
    def test_no_findings(self):
        self.assertFalse(audit(dict(EX,findings=[]))["review_required"])
    def test_bounds(self):
        r=audit(dict(EX,findings=[{"kind":"sync","start_ms":0,"end_ms":10000}]))
        self.assertEqual((r["windows"][0]["start_ms"],r["windows"][0]["end_ms"]),(0,10000))
    def test_bad_kind(self):
        with self.assertRaises(ValueError): audit(dict(EX,findings=[{"kind":"unknown","start_ms":1,"end_ms":2}]))
    def test_never_publish(self):
        self.assertFalse(audit(EX)["auto_publish"])
