import json
import unittest
from pathlib import Path
import workbench as w
ROOT=Path(__file__).resolve().parents[1]
class DesktopReference(unittest.TestCase):
    def setUp(self):self.data=json.loads((ROOT/'desktop.source.json').read_text(encoding='utf8'))
    def test_original_three_unchanged_count(self):self.assertEqual(len(w.load()['items']),3)
    def test_desktop_not_runtime(self):self.assertEqual(self.data['role'],'desktop-ui-reference-not-operating-system')
    def test_pinned_commit(self):self.assertEqual(self.data['commit'],'75a2db232f9c111eaa60b4991f9b620d56e622d2')
    def test_release_commit(self):self.assertEqual(self.data['release']['commit'],'4e5027d8f0c186f173008d733d1f6b3e32abba4e')
    def test_no_cloud_entitlement(self):self.assertIn('not actual account cloud allotment',self.data['claims']['workspace_reference'])
    def test_unverified_claims(self):
        for k in ('crypto_display','usage_limit_notifications'):self.assertIn('not established',self.data['claims'][k])
    def test_runtime_unexecuted(self):self.assertEqual(self.data['claims']['runtime'],'not executed')
    def test_linked_docs(self):
        for name in ('README.md','README.ja.md'):self.assertIn('docs/MUSE_DESKTOP.md',(ROOT/name).read_text(encoding='utf8'))
        doc=(ROOT/'docs/MUSE_DESKTOP.md').read_text(encoding='utf8');self.assertIn(self.data['commit'],doc);self.assertIn(self.data['release']['commit'],doc)
if __name__=='__main__':unittest.main()
