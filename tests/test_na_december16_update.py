import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ID='6b224500b91033e0fd9468f2'; HASH='4e582e09fd752b3d9c171cde1d5a922711e9e9dc42d89e9fed85dd79db0c5b12'
def load(p): return json.loads((ROOT/p).read_text())
class NaDecember16Tests(unittest.TestCase):
 def test_review_is_hash_bound_highlights(self):
  r=load('data/patch-reviews.json')[ID]
  self.assertEqual(HASH,r['contentHash']); self.assertEqual('highlights',r['detail']['coverage']); self.assertTrue(r['classScopeReviewed'])
  self.assertEqual({'brawler','gladiator','templar','assassin','ranger','sorcerer','spiritmaster','chanter','cleric'}, {x['classId'] for x in r['changes'] if x['classId']!='all'})
  brawler=next(x for x in r['changes'] if x['classId']=='brawler')
  self.assertIn('exclusive Fist weapon',brawler['description']['en']); self.assertNotIn('Gauntlets',brawler['description']['en'])
 def test_exact_na_inputs_and_tier_guard(self):
  s=load('data/skill-snapshot.json'); o=next(x for x in s['officialOverrides'] if x.get('sourceHash')==HASH)
  self.assertEqual('NA',o['region']); self.assertEqual(250,o['skills']['insignia-explosion']['fiveInsigniaPvePercent']); self.assertEqual(15,o['skills']['burst-arrow']['cooldownSeconds'])
  self.assertIn('final tiers remain unchanged',o['calculationState'])
 def test_brawler_dataset_not_invented(self):
  skills=load('data/skills.json'); self.assertFalse(any(x.get('classId')=='brawler' for x in skills))
 def test_known_issues_stay_in_evidence_queue(self):
  audit=load('data/coverage-audit.json')
  item=next(x for x in audit['items'] if x['id']=='na-20261216-season2-known-issues')
  self.assertEqual('needs-evidence',item['status'])
  self.assertIn('80,000 Combat Power and item level 2,100',item['finding']['en'])
  self.assertIn('/guides/dungeon-rewards/#dungeon-fire-temple',item['finding']['en'])
  self.assertIn('historical workaround only',item['finding']['en'])
if __name__=='__main__': unittest.main()
