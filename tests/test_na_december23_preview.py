import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ID = '6b25135b67990ceee566b990'
CONTENT_HASH = '9d94cc4a60d9502f0150ba89ceb54a0b6623b973248ca04046dcb789a39ca599'


def load(path):
    return json.loads((ROOT / path).read_text())


class NADecember23PreviewTest(unittest.TestCase):
    def test_general_notice_stays_an_official_link_card(self):
        news = load('data/news.json')
        source = next(x for x in news['sources'] if x['id'] == 'na-notice')
        item = next(x for x in source['items'] if x['id'] == ARTICLE_ID)
        self.assertEqual(item['reviewState'], 'official')
        self.assertIsNone(item['contentHash'])
        self.assertIsNone(item['reviewedAt'])
        self.assertEqual(item['summary'], {})
        self.assertEqual(item['changes'], [])

    def test_editorial_review_is_bound_to_the_official_body(self):
        review = load('research/na-december23-preview-review-2026-12-18.json')
        self.assertEqual(review['article']['contentHash'], CONTENT_HASH)
        self.assertEqual(review['article']['sourceUpdatedAt'], '2026-12-18T20:09:23.840Z')
        self.assertEqual(review['article']['reviewState'], 'official')
        self.assertEqual(review['coverage'], 'highlights')
        self.assertEqual(review['classification'], ['buff', 'adjustment', 'bugfix', 'system'])
        self.assertEqual(review['effectiveAt']['state'], 'announced')

    def test_audit_separates_official_facts_from_pending_verification(self):
        audit = load('data/coverage-audit.json')
        item = next(x for x in audit['items'] if x['id'] == 'na-20261223-dramata-system-class-preview')
        self.assertEqual(item['status'], 'needs-evidence')
        self.assertEqual(item['sources'][0]['contentHash'], CONTENT_HASH)
        for token in ('P1', 'Official facts:', 'Guide-impact interpretation:', 'Direct verification pending:'):
            self.assertIn(token, item['finding']['en'])
        for token in ('공식 확인 사실:', '공략 영향 해석:', '직접 검증 대기:'):
            self.assertIn(token, item['finding']['ko'])
        self.assertIn('/classes/sorcerer/', item['finding']['en'])
        self.assertIn('no Brawler class route exists', item['finding']['en'])

    def test_preview_does_not_create_numeric_or_ranking_inputs(self):
        review = load('research/na-december23-preview-review-2026-12-18.json')
        unsupported = ' '.join(review['notSupported'])
        for token in ('coefficient', 'cooldown', 'eDPS', 'historical DPS', 'final class tier'):
            self.assertIn(token, unsupported)
        skills = load('data/skills.json')
        self.assertFalse(any(x.get('classId') == 'brawler' for x in skills))


if __name__ == '__main__':
    unittest.main()
