import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ID = "6b219538b91033e0fd946860"
SOURCE_HASH = "8fc828c51c24bf82dae634db8a9c6f8eedfea3b2f857d9470e85b52c3938f008"


def load(path):
    return json.loads((ROOT / path).read_text())


class December16KrUpdateTests(unittest.TestCase):
    def test_patch_review_is_bound_to_current_source_hash(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        self.assertEqual(SOURCE_HASH, review["contentHash"])
        self.assertEqual("highlights", review["detail"]["coverage"])
        self.assertTrue(review["classScopeReviewed"])

    def test_siphon_fix_preserves_bug_history_and_stays_kr_only(self):
        snapshot = load("data/skill-snapshot.json")
        old = next(
            row for row in snapshot["officialOverrides"]
            if row.get("sourceHash") == "b70adc00f820436cf899b9010f573c1baad690c7887244d1604c28c3aa826684"
        )
        fixed = next(
            row for row in snapshot["officialOverrides"]
            if row.get("sourceHash") == SOURCE_HASH
        )
        self.assertEqual(45, old["skills"]["siphon"]["cooldownSeconds"])
        self.assertEqual("KR", fixed["region"])
        self.assertEqual(45, fixed["skills"]["siphon"]["beforeCooldownSeconds"])
        self.assertEqual(30, fixed["skills"]["siphon"]["cooldownSeconds"])
        self.assertTrue(fixed["skills"]["siphon"]["officialFixLive"])
        self.assertTrue(fixed["skills"]["siphon"]["directVerificationPending"])

    def test_source_revision_records_delay_and_corridor_replay(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        achievement = next(
            change for change in review["changes"]
            if change["subject"]["en"] == "Retroactive achievement progress delayed"
        )
        corridor = next(
            change for change in review["changes"]
            if change["subject"]["en"] == "Abyss Corridor keys and chests"
        )
        self.assertEqual("system", achievement["type"])
        self.assertIn("one extra", review["summary"]["en"])
        self.assertIn("rollout only", corridor["description"]["en"])

    def test_qualitative_fixes_do_not_create_damage_inputs(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        cold_storm = next(
            change for change in review["changes"]
            if change["classId"] == "sorcerer" and "Cold Storm" in change["subject"]["en"]
        )
        self.assertNotIn("before", cold_storm)
        self.assertNotIn("after", cold_storm)
        self.assertNotIn("damagePercent", cold_storm)


if __name__ == "__main__":
    unittest.main()
