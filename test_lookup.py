import json
import unittest
from pathlib import Path
import subprocess,sys
from lookup import lookup,normalize,load_manifest,ROOT
from tempfile import TemporaryDirectory
class LookupTests(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"guestbook.json").read_text(encoding="utf8"))
    def test_all_exact_entries(self):
        for group in ("project_notes","research_cases"):
            for key in self.m[group]:
                r=lookup(key,self.m)
                self.assertEqual(r["key"],key)
                self.assertTrue(r["found"])
                self.assertFalse(r["posting_authorized"])
                self.assertEqual(r["mode"],"read_only")
        self.assertEqual(lookup("https://github.com/OpenAI/OpenAI-Python/issues/4568",self.m)["key"],"openai/openai-python#4568")
    def test_no_fuzzy_or_untrusted_host(self):
        self.assertFalse(lookup("openai/openai-python#999999",self.m)["found"])
        for s in ("https://github.com.evil.invalid/openai/openai-python","https://github.com/openai/openai-python/issues/4568?redirect=evil","../repo","openai/../repo","https://github.com/openai/openai-python/pull/4568"):
            with self.assertRaises(ValueError):normalize(s)
    def test_ambiguous_index_refused(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"manifest.json";p.write_text('{"automated_posting":true,"automated_posting":false}')
            with self.assertRaises(ValueError):load_manifest(p)
        self.m["project_notes"]["OpenAI/OpenAI-Python#4568"]=self.m["research_cases"]["openai/openai-python#4568"]
        with self.assertRaises(ValueError):lookup("openai/openai-python#4568",self.m)
    def test_cli(self):
        for arg,code in [("openai/openai-python#4568",0),("openai/openai-python#1",1),("file:///etc/passwd",2)]:
            p=subprocess.run([sys.executable,"-B",str(ROOT/"lookup.py"),arg],capture_output=True,timeout=10)
            self.assertEqual(p.returncode,code)
