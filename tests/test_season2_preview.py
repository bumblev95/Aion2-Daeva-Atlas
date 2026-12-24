import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ID = '6b1c01e04e6662e14249edd3'
IMAGE_HASH = 'b00f361ec361340e42804d46b079f9d633e18ef26e239f53f5bfdc24b7154f42'


class Season2PreviewTest(unittest.TestCase):
    def test_general_notice_stays_an_official_link_card(self):
        news = json.loads((ROOT / 'data/news.json').read_text())
        source = next(x for x in news['sources'] if x['id'] == 'na-notice')
        item = next(x for x in source['items'] if x['id'] == ARTICLE_ID)
        self.assertEqual(item['reviewState'], 'official')
        self.assertIsNone(item['contentHash'])
        self.assertEqual(item['summary'], {})
        self.assertEqual(item['changes'], [])

    def test_review_is_bound_to_the_revised_official_image(self):
        review = json.loads((ROOT / 'research/na-season2-preview-review-2026-12-12.json').read_text())
        self.assertEqual(review['article']['contentHash'], IMAGE_HASH)
        self.assertEqual(review['article']['sourceUpdatedAt'], '2026-12-11T22:35:33.054Z')
        self.assertEqual(review['article']['reviewState'], 'official')
        self.assertEqual(review['coverage'], 'highlights')
        self.assertEqual(review['classification'], ['system'])
        self.assertIn('exact visual delta', review['article']['revisionNote'])

    def test_coverage_keeps_preview_separate_from_live_na_rules(self):
        audit = json.loads((ROOT / 'data/coverage-audit.json').read_text())
        item = next(x for x in audit['items'] if x['id'] == 'na-20261216-season2-brawler-202701-housing')
        self.assertEqual(item['status'], 'needs-evidence')
        self.assertIn(IMAGE_HASH, {s['contentHash'] for s in item['sources']})
        self.assertIn('the four-minute timer is for Hard, not Normal', item['finding']['en'])
        for token in ('P1', '180,000', '100-player', '1,000,000 Bound Kina'):
            self.assertIn(token, item['finding']['en'])
        self.assertIn('계획값', item['finding']['ko'])
        self.assertIn('/guides/abyss-outland/', item['finding']['en'])

    def test_preview_does_not_create_skill_or_ranking_inputs(self):
        review = json.loads((ROOT / 'research/na-season2-preview-review-2026-12-12.json').read_text())
        unsupported = ' '.join(review['notSupported'])
        for token in ('coefficient', 'eDPS', 'final tier', 'complete review'):
            self.assertIn(token, unsupported)


if __name__ == '__main__':
    unittest.main()
