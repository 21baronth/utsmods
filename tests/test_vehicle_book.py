"""The kit linked in the Hub must reproduce both native registration pairs."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

class KitTest(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        addons=root/'site/addons'
        info=(root/'vehicle-book.html').read_text(encoding='utf-8-sig')
        kit=addons/'Vehicle-Book-Creator-Kit-v1.zip'
        example=addons/'example.dustfox.json'
        for path in (kit,example):
            self.assertIn('href="addons/'+path.name+'"',info)
        with TemporaryDirectory() as tmp, ZipFile(kit) as z:
            self.assertEqual(set(z.namelist()),{'README.md','vehicle_book.py','native_table.py','MODDING_POLICY.md',
                             'example.dustfox.json','example.trailpod.json','SHA256.txt'})
            self.assertEqual(json.loads(z.read(example.name)),json.loads(example.read_bytes()))
            for line in z.read('SHA256.txt').decode().splitlines():
                checksum,name=line.split('  ')
                self.assertEqual(hashlib.sha256(z.read(name)).hexdigest(),checksum)
            z.extractall(tmp)
            for f in Path(tmp).glob('*.json'):
                subprocess.run([sys.executable,'vehicle_book.py',f.name,'--emit','stage'],
                               cwd=tmp,check=True,capture_output=True)
                folder=Path(tmp)/'stage/UnderTheSandREDUX/Content/VehicleBook'
                self.assertEqual(json.loads((folder/f.name).read_bytes()),json.loads(f.read_bytes()))
                marker=folder/'Registry'/('VB'+f.stem.encode().hex())
                for ext in ('.uasset','.uexp'):
                    self.assertTrue(marker.with_suffix(ext).stat().st_size)

if __name__=='__main__':unittest.main()
