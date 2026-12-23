import unittest
from release_dates import dates, advance
from packages import mod_releases


class ReleaseHistory(unittest.TestCase):
    def test_previous(self):
        rows = [dict(tag_name=t, published_at=f'2026-12-{d}T12:34:00Z', draft=d==21)
                for d,t in [(17,'v2.0.0-beta17'),(19,'vehicle-book-v0.4'),(21,'draft'),(22,'v2.17.1')]]
        text = dates(mod_releases('uttaf', rows), 'v2.17.1')
        self.assertIn('22 Dec 2026, 12:34 UTC', text)
        self.assertIn('Previous v2.0.0-beta17', text)
        self.assertIn('17 Dec 2026', text)

    def test_first(self):
        self.assertNotIn('Previous', dates([dict(tag_name='v1', published_at='2026-12-17T12:34:00Z',draft=False)],'v1'))

    def test_refresh(self):
        old = advance({'posted':'first'}, 'a', 'second')
        self.assertEqual(old, advance(old,'a','third'))
        self.assertEqual(advance(old,'b','fourth')['previous'], 'second')
