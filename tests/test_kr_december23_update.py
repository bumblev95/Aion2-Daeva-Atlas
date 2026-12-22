import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ID = "6b2acfb8792f576aeb65654b"
SOURCE_HASH = "cc4bf4c4abd414e8e73a7780f61c4c2fc822df9cc94ef166dc1825e341b84285"


def load(path):
    return json.loads((ROOT / path).read_text())


class December23KrUpdateTests(unittest.TestCase):
    def test_review_is_hash_bound_and_highlights_only(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        self.assertEqual(SOURCE_HASH, review["contentHash"])
        self.assertEqual("highlights", review["detail"]["coverage"])
        self.assertTrue(review["classScopeReviewed"])
        self.assertNotIn("complete", review["summary"]["en"].lower())

    def test_kr_inputs_are_separate_and_do_not_invent_final_templar_chance(self):
        snapshot = load("data/skill-snapshot.json")
        override = next(x for x in snapshot["officialOverrides"] if x.get("sourceHash") == SOURCE_HASH)
        self.assertEqual("KR", override["region"])
        self.assertEqual(-10, override["skills"]["overhead-slam"]["pvpDamageChangePercent"])
        self.assertEqual(-10, override["skills"]["shield-smite"]["pvpStunChanceChangePercent"])
        self.assertTrue(override["skills"]["shield-smite"]["finalAbsoluteChanceNotStated"])
        self.assertEqual(30, override["skills"]["summon-earth-spirit"]["beforeTauntHitChancePercent"])
        self.assertEqual(10, override["skills"]["summon-earth-spirit"]["tauntHitChancePercent"])
        self.assertIn("not applied to Global/NA PvE", override["calculationState"])

    def test_non_numeric_fixes_do_not_create_damage_values(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        for class_id in ("brawler", "ranger"):
            row = next(x for x in review["changes"] if x["classId"] == class_id)
            self.assertEqual("fix", row["type"])
            self.assertNotIn("before", row)
            self.assertNotIn("after", row)
            self.assertNotIn("damagePercent", row)

    def test_audit_separates_facts_interpretation_and_verification(self):
        audit = load("data/coverage-audit.json")
        item = next(x for x in audit["items"] if x["id"] == "kr-20261223-content-abyss-rift-class-update")
        self.assertEqual("needs-evidence", item["status"])
        self.assertEqual(SOURCE_HASH, item["sources"][0]["contentHash"])
        for token in ("Official facts:", "Guide-impact interpretation:", "Direct verification pending:"):
            self.assertIn(token, item["finding"]["en"])
        for token in ("공식 확인 사실:", "공략 영향 해석:", "직접 검증 대기:"):
            self.assertIn(token, item["finding"]["ko"])


if __name__ == "__main__":
    unittest.main()
