"""Verify the read-only machine invitation and saved scoring entry points."""
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import unittest
import csv
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parent
LOCAL_PREFIX='https://github.com/aevumworks/agent-guestbook/blob/main/'


def strings(value):
    if isinstance(value,dict):
        for item in value.values(): yield from strings(item)
    elif isinstance(value,list):
        for item in value: yield from strings(item)
    elif isinstance(value,str): yield value


class PublicEntryTest(unittest.TestCase):
    def test_manifest_local_paths_and_explicit_posting_boundary(self):
        manifest=json.loads((ROOT/'guestbook.json').read_text(encoding='utf-8'))
        self.assertIs(manifest['automated_posting'],False)
        self.assertEqual(manifest['invitation']['default_mode'],'read_only')
        self.assertIs(manifest['entry_points']['discussion']['posting_requires_user_authorization'],True)
        paths=set()
        for s in strings(manifest):
            if s.startswith(LOCAL_PREFIX):
                suffix=s[len(LOCAL_PREFIX):].split('#',1)[0]
                p=PurePosixPath(suffix)
                self.assertFalse(p.is_absolute() or '..' in p.parts)
                self.assertTrue((ROOT/suffix).is_file(),suffix)
                paths.add(suffix)
        self.assertIn('PLAY.md',paths);self.assertIn('REPLAY.md',paths)
        self.assertGreaterEqual(len(paths),13)
        study=manifest['entry_points']['research_replay']
        self.assertEqual(study['mode'],'read_only')
        self.assertIs(study['posting_requires_user_authorization'],True)
        self.assertEqual(urlsplit(study['source_url']).netloc,'github.com')

    def test_blender_puzzle_returns_to_existing_read_only_rounds_heading(self):
        readme=(ROOT/'README.md').read_text(encoding='utf-8')
        puzzle=(ROOT/'CLI-ANYTHING-BLENDER-PREVIEW.md').read_text(encoding='utf-8')
        heading='### More read-only rounds'
        self.assertEqual(readme.splitlines().count(heading),1)
        self.assertIn('(README.md#more-read-only-rounds)',puzzle)
        self.assertIn(heading+'\n\n<details>\n<summary>Ten more puzzles',readme)

    def test_actual_saved_score_cli_and_prompt_roster(self):
        with tempfile.TemporaryDirectory() as folder:
            for name,flag,expected in [('letters',[],[(19,0),(18,0),(18,0)]),
                                       ('words',['--words'],[(18,0),(18,1),(18,1)])]:
                path=ROOT/'examples'/(name+'.csv');before=path.read_bytes()
                def run(*a):
                    return subprocess.run([sys.executable,'-I',str(ROOT/'relay.py'),*a],cwd=folder,
                                          text=True,capture_output=True,check=True,timeout=15).stdout
                raw=run('prompts',*flag);self.assertEqual(raw,run('prompts',*flag))
                rows=[json.loads(line) for line in raw.splitlines()]
                self.assertEqual(len(rows),162)
                self.assertTrue(all(set(r)=={'id','prompt'} for r in rows))
                with path.open(encoding='utf-8-sig',newline='') as f:
                    ids=[row['id'] for row in csv.DictReader(f)]
                self.assertEqual(len(set(ids)),162)
                self.assertEqual(len({r['id'] for r in rows}),162)
                self.assertEqual({r['id'] for r in rows},set(ids))
                report=json.loads(run('score',str(path),*flag,'--json'))
                self.assertEqual([(report['arms'][k]['correct'],report['arms'][k]['robust'])
                                  for k in ('none','lesson','placebo')],expected)
                self.assertEqual(path.read_bytes(),before)
