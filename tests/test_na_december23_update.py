import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ID = "6b2b7f80792f576aeb6565a1"
SOURCE_HASH = "40d9c62d25d48a6be5b6e6492408301a8e22ab02542b6ce3044146b33b8a10aa"


def load(path):
    return json.loads((ROOT / path).read_text())


class December23NaUpdateTests(unittest.TestCase):
    def test_review_is_hash_bound_and_highlights_only(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        self.assertEqual(SOURCE_HASH, review["contentHash"])
        self.assertEqual("highlights", review["detail"]["coverage"])
        self.assertTrue(review["classScopeReviewed"])
        self.assertNotIn("complete", review["summary"]["en"].lower())
        self.assertEqual(
            {"templar", "sorcerer", "spiritmaster", "chanter", "cleric", "brawler"},
            {row["classId"] for row in review["changes"] if row["classId"] != "all"},
        )

    def test_explicit_na_inputs_are_regional_and_history_safe(self):
        snapshot = load("data/skill-snapshot.json")
        override = next(x for x in snapshot["officialOverrides"] if x.get("sourceHash") == SOURCE_HASH)
        self.assertEqual("NA", override["region"])
        self.assertEqual(-20, override["skills"]["hellfire"]["approximatePveDamageChangePercent"])
        self.assertEqual(130, override["skills"]["summon-fire-spirit"]["summonerCombatSpeedInheritancePercent"])
        self.assertEqual(50, override["skills"]["recuperation"]["baseHealingChangePercent"])
        self.assertEqual(50, override["skills"]["noble-aura"]["approximatePveDamageChangePercent"])
        self.assertIn("historical observations", override["calculationState"])
        self.assertIn("final tiers remain unchanged", override["calculationState"])

    def test_bug_fixes_do_not_create_damage_values(self):
        review = load("data/patch-reviews.json")[ARTICLE_ID]
        templar = next(row for row in review["changes"] if row["classId"] == "templar")
        self.assertEqual("fix", templar["type"])
        self.assertNotIn("before", templar)
        self.assertNotIn("after", templar)
        self.assertIn("No damage", templar["description"]["en"])

    def test_audit_separates_facts_interpretation_and_verification(self):
        audit = load("data/coverage-audit.json")
        item = next(x for x in audit["items"] if x["id"] == "na-20261223-dramata-system-class-implementation")
        self.assertEqual(SOURCE_HASH, item["sources"][0]["contentHash"])
        for token in ("Official facts:", "Guide-impact interpretation:", "Direct verification pending:"):
            self.assertIn(token, item["finding"]["en"])
        for token in ("공식 확인 사실:", "공략 영향 해석:", "직접 검증 대기:"):
            self.assertIn(token, item["finding"]["ko"])


if __name__ == "__main__":
    unittest.main()
