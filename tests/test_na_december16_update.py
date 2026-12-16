import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ID='6b224500b91033e0fd9468f2'; HASH='0f31a0bf91aec4f93987fb36b78c8409d091011ed2bfd08e5a443d32b334a16a'
def load(p): return json.loads((ROOT/p).read_text())
class NaDecember16Tests(unittest.TestCase):
 def test_review_is_hash_bound_highlights(self):
  r=load('data/patch-reviews.json')[ID]
  self.assertEqual(HASH,r['contentHash']); self.assertEqual('highlights',r['detail']['coverage']); self.assertTrue(r['classScopeReviewed'])
  self.assertEqual({'brawler','gladiator','templar','assassin','ranger','sorcerer','spiritmaster','chanter','cleric'}, {x['classId'] for x in r['changes'] if x['classId']!='all'})
 def test_exact_na_inputs_and_tier_guard(self):
  s=load('data/skill-snapshot.json'); o=next(x for x in s['officialOverrides'] if x.get('sourceHash')==HASH)
  self.assertEqual('NA',o['region']); self.assertEqual(250,o['skills']['insignia-explosion']['fiveInsigniaPvePercent']); self.assertEqual(15,o['skills']['burst-arrow']['cooldownSeconds'])
  self.assertIn('final tiers remain unchanged',o['calculationState'])
 def test_brawler_dataset_not_invented(self):
  skills=load('data/skills.json'); self.assertFalse(any(x.get('classId')=='brawler' for x in skills))
if __name__=='__main__': unittest.main()
