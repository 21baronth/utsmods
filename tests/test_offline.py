"""Exercise the release decision without writing to GitHub."""
from copy import deepcopy
from hashlib import sha256
import json
import unittest
from unittest.mock import patch

import offline
from packages import names
from windows import marker, companions, MENU
from packages import verify
from io import BytesIO
from zipfile import ZipFile


def release(key, tag='v1.0.0'):
    filename = f'UnderTheSand_{names[key]}_{tag}_1_P.pak'
    return dict(tag_name=tag, published_at='2026-01-01', draft=False, prerelease=True,
                body='Update 36 (Windows build 27473603)',
                assets=[dict(name=filename, state='uploaded', digest='sha256:'+'a'*64),
                        dict(name=f'{key}_{tag}_Installer.zip', state='uploaded')])


class ReleaseTest(unittest.TestCase):
    def test_camper_installer_uses_verified_beta_archives(self):
        from packages import describe
        repo = 'utskangaroo'
        for tag in ('v0.8.1', 'v0.8.2'):
            r = release(repo, tag)
            r['assets'].pop()
            for suffix in ('Public_Beta','Optional_Compatibility'):
                with self.assertRaises(ValueError):
                    describe(repo, lambda *_: [r])
                r['assets'].append(dict(name=f'Kangaroo_{tag}_{suffix}.zip', state='uploaded'))
            self.assertEqual(describe(repo,lambda *_:[r])[2],f'utskangaroo_{tag}_Installer.zip')

    def test_manual_camper_betas_do_not_replace_installer(self):
        from packages import describe
        repo = 'utskangaroo'
        releases = [release(repo, tag) for tag in ('v0.8.0','v0.6.0','v0.5.1')]
        for r in releases[:2]:
            r['assets'].pop()
        self.assertEqual(describe(repo, lambda *_: releases)[2], 'utskangaroo_v0.5.1_Installer.zip')
        releases[-1]['assets'].pop()
        with self.assertRaises(ValueError):
            describe(repo, lambda *_: releases)

    def setUp(self):
        self.releases = {key:[release(key)] for key in names}
        self.before = offline.catalog(self.read)
        checksum = '2'*64
        name = 'Baron-Mod-Installer-1.0.3.exe'
        notes = offline.notes(self.before, name, checksum)
        self.releases['utsmods'] = [
            dict(tag_name='installer-v1.0.3', body=notes, draft=False, prerelease=False,
                 assets=[dict(name=name, state='uploaded', digest='sha256:'+checksum)])]

    def test_vehicle_book_keeps_installer_on_base_uttaf(self):
        self.releases['uttaf'].insert(0, dict(tag_name='vehicle-book-v0.4.0',
            published_at='2026-12-22', draft=False, prerelease=False, assets=[]))
        self.assertEqual(offline.catalog(self.read), self.before)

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

    def test_guide_rebuild_is_independent_of_five_gameplay_mods(self):
        changed = deepcopy(self.before)
        changed['shortcuts']['digest'] = '1'*64
        self.assertEqual(offline.next_version(changed, self.read), '1.0.4')
        self.assertEqual(companions(changed), companions(self.before))
        self.assertEqual(len(changed['mods']), 5)

    def test_menu_stays_separate_from_compatibility_patches(self):
        files = companions(self.before)
        self.assertEqual(files[0], MENU)
        self.assertEqual(len(set(files)), 6)
        self.assertIn('utswagon_v1.0.0_Installer.zip', files)
        self.assertEqual(len(self.before['patches']), 7)

    def test_generated_installers_require_the_same_menu(self):
        footer = bytes.fromhex('e1126f5a')
        main = b'main' + footer
        menu = b'menu' + footer
        def package(extra):
            stream = BytesIO()
            with ZipFile(stream, 'w') as z:
                z.writestr('mod.pak', main)
                for name in ['Install.cmd', 'Repair.cmd', 'Install.ps1', 'MODDING_POLICY.md', 'Readme.txt']:
                    z.writestr(name, b'test')
                for name, data in extra.items():
                    z.writestr('Patches/' + name, data)
            return stream.getvalue()
        with patch('packages.hashes', {}):
            args = ('uttaf', 'mod.pak', main)
            verify(*args, package({}), None)
            verify(*args, package({MENU: menu}), None, menu)
            for other in [{}, {MENU: footer}, {MENU: menu, 'extra': b'other'}]:
                with self.assertRaises(ValueError):
                    verify(*args, package(other), None, menu)

    def test_repair_app_must_match_script_and_patch_set(self):
        def archive(members):
            b = BytesIO()
            with ZipFile(b, 'w') as z:
                for name, data in members.items():
                    z.writestr(name, data)
            return b.getvalue()
        app = 'BaronPatchRepair-1.0.5.exe'
        main = b'mod' + bytes.fromhex('e1126f5a')
        patch_data = b'patch' + bytes.fromhex('e1126f5a')
        def test_package(payload, correct_digest=True):
            helper = b'MZ' + archive(payload)
            digest = sha256(helper).hexdigest().encode() if correct_digest else b'wrong'
            records = dict.fromkeys(['Install.cmd', 'Repair.cmd', 'Readme.txt', 'MODDING_POLICY.md'], b'doc')
            records.update({app: helper, 'Install.ps1': digest, 'mod.pak': main, 'Patches/fix.pak': patch_data})
            verify('uttaf', 'mod.pak', main, archive(records), None)
        with patch('packages.hashes', {'fix.pak': sha256(patch_data).hexdigest()}):
            test_package({'fix.pak': patch_data})
            with self.assertRaises(ValueError):
                test_package({'fix.pak': patch_data}, False)
            for payload in [{}, {'fix.pak': main}, {'fix.pak': patch_data, 'extra': main}]:
                with self.assertRaises(ValueError):
                    test_package(payload)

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
