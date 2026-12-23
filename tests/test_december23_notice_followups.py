import json
import unittest
from pathlib import Path

import advancedguides
import ludra


ROOT = Path(__file__).resolve().parents[1]
BASE = '/Aion2-Daeva-Atlas/'


class December23NoticeFollowups(unittest.TestCase):
    def test_ludra_guides_replace_active_event_goal_with_title_claim(self):
        for slug in ('na-ludra', 'endgame-crafts'):
            for lang, claim, stale in (
                ('en', 'Check inventory to claim and equip yours', 'ranked-title places are open again'),
                ('ko', '인벤토리에서 수령해 장착하세요', '순위 칭호 자리가 다시 열렸고'),
            ):
                with self.subTest(slug=slug, lang=lang):
                    page = advancedguides.render(slug, lang, BASE)
                    self.assertIn(claim, page)
                    self.assertIn(ludra.TITLE_DISTRIBUTION, page)
                    self.assertNotIn(stale, page)

    def test_notice_updates_do_not_enter_the_patch_review_queue(self):
        news = json.loads((ROOT / 'data/news.json').read_text())
        items = {item['id']: item for source in news['sources'] for item in source['items']}
        for article in ('6b2b4740792f576aeb65658e', '6b2b2b20792f576aeb65658c',
                        '6b2b7131180fd380b8a0c5d7', '6b2ba08c792f576aeb6565c6'):
            with self.subTest(article=article):
                entry = items[article]
                self.assertEqual(('news', 'official'), (entry['kind'], entry['reviewState']))
                self.assertIsNone(entry['reviewedAt'])
                self.assertFalse(entry['changes'])
