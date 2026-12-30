import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import workbench as w
class Sources(unittest.TestCase):
    def setUp(self):self.d=w.load()
    def test_count(self):self.assertEqual(len(self.d['items']),3)
    def test_ids(self):self.assertEqual(set(x['id'] for x in self.d['items']),set(w.IDS))
    def test_bad_sha(self):
        self.d['items'][0]['commit']='main'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_url(self):
        self.d['items'][0]['url']='https://other.invalid'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_duplicate(self):
        self.d['items'][1]=self.d['items'][0]
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_bad_path(self):
        self.d['items'][0]['readme']='../readme.md'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_bad_release(self):
        self.d['items'][0]['release']['commit']='main'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_pre(self):
        self.d['items'][0]['release']['prerelease']=True
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_no_execution_claim(self):
        self.d['items'][0]['verification']='tested'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_license_unknown(self):self.assertTrue(all(x['github_license'] is None for x in self.d['items']))
    def test_catalog(self):
        text=(w.ROOT/'docs/CATALOG.md').read_text(encoding='utf-8')
        for r in self.d['items']:self.assertIn(r['commit'],text);self.assertIn(r['release']['commit'],text)
class Plans(unittest.TestCase):
    def test_all(self):self.assertEqual(len(w.plan(w.load(),'all')['components']),3)
    def test_single(self):self.assertEqual([x['id'] for x in w.plan(w.load(),'memory')['components']],['memory'])
    def test_pending(self):self.assertTrue(all(g['status']=='pending' for r in w.plan(w.load(),'all')['components'] for g in r['gates']))
    def test_unknown(self):
        with self.assertRaises(w.ReviewError):w.plan(w.load(),'unknown')
    def test_voice_consent(self):self.assertIn('consent',w.plan(w.load(),'emotion')['components'][0]['gates'][2]['requirement'])
    def test_memory_off(self):self.assertIn('Default off',w.plan(w.load(),'memory')['components'][0]['gates'][0]['requirement'])
    def test_wardrobe_baseline(self):self.assertIn('fixed approved base',w.plan(w.load(),'wardrobe')['components'][0]['gates'][0]['requirement'])
    def test_readonly(self):
        with patch('socket.socket',side_effect=AssertionError),patch('subprocess.Popen',side_effect=AssertionError),redirect_stdout(io.StringIO()) as out:
            self.assertEqual(w.main(['plan','all']),0);self.assertEqual(json.loads(out.getvalue())['mode'],'reference-only-no-execution')
if __name__=='__main__':unittest.main()
