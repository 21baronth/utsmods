"""Exercise the release decision without writing to GitHub."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

import offline
from packages import names
from windows import marker


def release(key, tag='v1.0.0'):
    filename = f'UnderTheSand_{names[key]}_{tag}_1_P.pak'
    return dict(tag_name=tag, published_at='2026-01-01', draft=False, prerelease=True,
                body='Update 36 (Windows build 27473603)',
                assets=[dict(name=filename, state='uploaded', digest='sha256:'+'a'*64),
                        dict(name=f'{key}_{tag}_Installer.zip', state='uploaded')])


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.releases = {key:[release(key)] for key in names}
        self.before = offline.catalog(self.read)
        checksum = '2'*64
        name = 'Baron-Mod-Installer-1.0.3.exe'
        notes = offline.notes(self.before, name, checksum)
        self.releases['utsmods'] = [
            dict(tag_name='installer-v1.0.3', body=notes, draft=False, prerelease=False,
                 assets=[dict(name=name, state='uploaded', digest='sha256:'+checksum)])]

    def read(self, repo, path):
        return self.releases[repo]

    def test_every_mod_triggers_a_rebuild_including_prereleases(self):
        for key in names:
            with self.subTest(key=key):
                new = release(key, 'v1.0.1-beta2.1' if key == 'uttaf' else 'v1.0.1')
                new['published_at'] = '2026-01-02'
                self.releases[key].append(new)
                self.assertEqual(offline.next_version(offline.catalog(self.read),self.read),'1.0.4')
                self.releases[key].pop()

    def test_hash_change_without_renaming(self):
        self.releases['utswagon'][0]['assets'][0]['digest'] = 'sha256:'+'b'*64
        self.assertNotEqual(marker(self.before), marker(offline.catalog(self.read)))

    def test_unchanged_and_draft_skipped(self):
        draft = release('utswagon','v9.0.0')
        draft.update(draft=True, published_at=None)
        self.releases['utswagon'].append(draft)
        self.assertIsNone(offline.next_version(offline.catalog(self.read),self.read))

    def test_mixed_game_versions_and_missing_asset_stop_build(self):
        item = self.releases['uttaf'][0]
        item['body'] = 'Update 37 (Windows build 12345)'
        with self.assertRaises(ValueError):
            offline.catalog(self.read)
        item['assets'].pop()
        with self.assertRaises(ValueError):
            offline.catalog(self.read)

    def test_changed_while_building(self):
        newer = deepcopy(self.before)
        newer['mods']['utsroadrituals']['digest']='c'*64
        with patch('offline.Path.read_text',return_value=json.dumps(dict(self.before,version='1.0.4'))), \
             patch('offline.catalog',return_value=newer), patch('offline.subprocess.run') as upload:
            with self.assertRaises(RuntimeError):
                offline.publish()
            upload.assert_not_called()

    def test_mismatched_published_checksum_rejected(self):
        self.releases['utsmods'][0]['assets'][0]['digest']='sha256:'+'e'*64
        with self.assertRaises(ValueError):
            offline.next_version(self.before,self.read)
