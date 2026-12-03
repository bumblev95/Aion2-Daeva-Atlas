import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE = "6b0f20382f6f863e479f6cef"
HASH = "99cc94e3995147ae71020b40fa42c2d08da656df9cd480a8461d26ba6e6d101e"
NA_ARTICLE = "6b0fd000aeebab965ff06ba5"
NA_HASH = "e5abd4eed416ff572243522fc18c6763f13106138a40a956de784fdd7e1efaa8"
KNOWN_ISSUES_ARTICLE = "6b0f51702f6f863e479f6cf5"


class December2UpdateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.feed = json.loads((ROOT / "data/news.json").read_text())
        cls.reviews = json.loads((ROOT / "data/patch-reviews.json").read_text())
        cls.snapshot = json.loads((ROOT / "data/skill-snapshot.json").read_text())
        cls.audit = json.loads((ROOT / "data/coverage-audit.json").read_text())

    def test_patch_is_hash_bound_and_covers_every_kr_class(self):
        item = next(
            item
            for source in self.feed["sources"]
            for item in source["items"]
            if item["id"] == ARTICLE
        )
        review = self.reviews[ARTICLE]
        self.assertEqual(item["contentHash"], HASH)
        self.assertEqual(review["contentHash"], HASH)
        self.assertEqual(item["reviewState"], "reviewed")
        self.assertEqual(review["detail"]["coverage"], "highlights")
        self.assertEqual(
            {row["classId"] for row in review["changes"]},
            {
                "all",
                "gladiator",
                "templar",
                "assassin",
                "brawler",
                "chanter",
                "ranger",
                "sorcerer",
                "spiritmaster",
                "cleric",
            },
        )
        self.assertNotEqual(review["reviewedAt"], item["publishedAt"])

    def test_exact_inputs_stay_kr_scoped(self):
        override = next(
            row for row in self.snapshot["officialOverrides"] if row["sourceHash"] == HASH
        )
        self.assertEqual(override["region"], "KR")
        self.assertEqual(override["effectiveAt"], "2026-12-02")
        self.assertEqual(
            override["skills"]["ruinous-blow"]["specialization3ChargeSeconds"],
            [40, 20],
        )
        self.assertEqual(
            override["skills"]["evasion-contract"][
                "specialization1ProjectileImmunityChancePercent"
            ],
            25,
        )
        self.assertEqual(
            override["skills"]["radiant-benediction"][
                "selfAllElementDamageAmplificationPercentAtLevel1"
            ],
            0.3,
        )
        self.assertIn("not applied", override["calculationState"])

    def test_revised_source_records_nightmare_as_a_kr_mode_rule(self):
        change = next(
            row
            for row in self.reviews[ARTICLE]["changes"]
            if row["subject"]["en"] == "Nightmare positional amplification"
        )
        self.assertEqual(change["type"], "system")
        self.assertIn("50%", change["after"]["en"])
        self.assertIn("not applied", next(
            row for row in self.snapshot["officialOverrides"] if row["sourceHash"] == HASH
        )["calculationState"])

    def test_na_patch_is_reviewed_without_class_or_edps_inputs(self):
        item = next(
            item
            for source in self.feed["sources"]
            for item in source["items"]
            if item["id"] == NA_ARTICLE
        )
        review = self.reviews[NA_ARTICLE]
        self.assertEqual(item["contentHash"], NA_HASH)
        self.assertEqual(item["reviewState"], "reviewed")
        self.assertEqual(review["contentHash"], NA_HASH)
        self.assertEqual(review["detail"]["coverage"], "highlights")
        self.assertEqual({row["classId"] for row in review["changes"]}, {"all"})
        self.assertNotIn(
            NA_HASH,
            {row["sourceHash"] for row in self.snapshot["officialOverrides"]},
        )
        self.assertIn("No class skill", review["summary"]["en"])

    def test_na_exact_values_and_missing_absolute_ludra_reward_are_preserved(self):
        changes = {
            row["subject"]["en"]: row for row in self.reviews[NA_ARTICLE]["changes"]
        }
        self.assertEqual(
            changes["Event Bargott Frenzy timer"]["before"]["en"], "8 minutes"
        )
        self.assertEqual(
            changes["Event Bargott Frenzy timer"]["after"]["en"], "10 minutes"
        )
        self.assertEqual(
            changes["Temporary Expedition/Transcendence cube limits"]["after"]["en"],
            "No Membership 2; Membership 3",
        )
        self.assertNotIn("before", changes["Ludra Kina reward"])
        self.assertEqual(changes["Ludra Kina reward"]["after"]["en"], "Kina reward ×2")

    def test_na_revision_records_targeted_corridor_restoration(self):
        changes = {
            row["subject"]["en"]: row for row in self.reviews[NA_ARTICLE]["changes"]
        }
        restoration = changes["Abyss corridor targeted restoration"]
        self.assertEqual(restoration["type"], "system")
        self.assertIn("20,000 Abyss Points", restoration["after"]["en"])
        self.assertIn("Level 45", restoration["description"]["en"])
        self.assertIn("Item Level 1,000", restoration["description"]["en"])
        self.assertIn("not a recurring reward", restoration["impact"]["en"])

    def test_qualitative_fixes_do_not_invent_damage_values(self):
        fixes = [row for row in self.reviews[ARTICLE]["changes"] if row["type"] == "fix"]
        self.assertGreaterEqual(len(fixes), 3)
        self.assertTrue(all("before" not in row and "after" not in row for row in fixes))
        self.assertTrue(
            any("피해율" in row["impact"]["ko"] for row in fixes),
            "At least one fix should explicitly explain why no damage percentage was added.",
        )

    def test_direct_verification_gap_is_recorded(self):
        row = next(
            item
            for item in self.audit["items"]
            if item["id"] == "kr-20261202-classes-ludra-pvp"
        )
        self.assertEqual(row["status"], "needs-evidence")
        self.assertEqual(row["sources"][0]["contentHash"], HASH)
        self.assertIn("최종 티어", row["finding"]["ko"])
        na = next(
            item
            for item in self.audit["items"]
            if item["id"] == "na-20261202-winter-ludra-abyss"
        )
        self.assertEqual(na["status"], "needs-evidence")
        self.assertEqual(na["sources"][0]["contentHash"], NA_HASH)
        self.assertIn("직접 검증", na["finding"]["ko"])

    def test_revised_known_issue_stays_an_official_notice(self):
        item = next(
            item
            for source in self.feed["sources"]
            for item in source["items"]
            if item["id"] == KNOWN_ISSUES_ARTICLE
        )
        self.assertEqual(item["kind"], "news")
        self.assertEqual(item["reviewState"], "official")
        self.assertEqual(item["bodyState"], "not-required")
        self.assertIsNone(item["contentHash"])
        self.assertIn("14:32", item["title"])

    def test_brawler_rage_issue_is_an_unresolved_kr_evidence_gap(self):
        row = next(
            item
            for item in self.audit["items"]
            if item["id"] == "kr-20261202-classes-ludra-pvp"
        )
        self.assertIn("폭주", row["finding"]["ko"])
        self.assertIn("미수정", row["finding"]["ko"])
        self.assertIn("no correction date, coefficient", row["finding"]["en"])
        self.assertTrue(
            any(KNOWN_ISSUES_ARTICLE in source["url"] for source in row["sources"])
        )

    def test_new_interaction_key_issue_stays_in_the_official_notice_and_audit(self):
        row = next(
            item
            for item in self.audit["items"]
            if item["id"] == "kr-20261202-classes-ludra-pvp"
        )
        self.assertIn("Ctrl / Shift", row["finding"]["en"])
        self.assertIn("12월 9일", row["finding"]["ko"])
        self.assertIn("/start/?view=settings#field-tips", row["finding"]["en"])


if __name__ == "__main__":
    unittest.main()
