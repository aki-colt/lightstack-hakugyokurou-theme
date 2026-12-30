import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
from build import build


class BundleTest(unittest.TestCase):
    def test_hashes_and_slots(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            build(d)
            e, = json.loads((d / 'index.json').read_bytes())['Entries']
            for field in ('Icon', 'Preview', 'Package'):
                data = (d / e[field]['URL']).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), e[field]['SHA256'])
            p = json.loads(data)
            archive = d / ("hakugyokurou-" + e["Version"] + ".zip")
            with zipfile.ZipFile(archive) as z:
                self.assertEqual(z.namelist(), ["manifest.json", "theme.json"])
                self.assertEqual(z.read("theme.json"), data)
                self.assertEqual(json.loads(z.read("manifest.json")), e)
                self.assertEqual(e["Package"]["URL"], "theme.json")
            self.assertLessEqual(archive.stat().st_size, 256 * 1024)
            with tempfile.TemporaryDirectory() as check:
                build(Path(check))
                self.assertEqual(archive.read_bytes(), (Path(check)/archive.name).read_bytes())
            self.assertEqual(p['ID'], e['ID'])
            self.assertEqual(p['Version'], e['Version'])
            self.assertTrue({'brand','nav.folders','nav.library','nav.collections','action.search','action.upload',
                             'path.separator','action.filter','file.folder','player.play','player.pause'} <= p['Icons'].keys())
            for role in ('search','upload','path','crumb','current','dialog','transport','menu','form','player'):
                self.assertIn(role, p['Controls'])
            self.assertEqual(p['Controls']['search']['Focus'], 'surface')
            sheet = p["Sheet"]
            self.assertEqual(sheet["Version"], 1)
            self.assertIn("nav.settings", sheet["IDs"])
            self.assertNotIn("nav.refresh", sheet["IDs"])
            self.assertNotEqual(sheet["IDs"]["nav.upload"]["Art"]["Image"],
                                sheet["IDs"]["library.search"]["Art"]["Image"])
            for style in p['Controls'].values():
                if 'IconSize' in style:
                    self.assertIn(style['IconSize'], range(14, 25))
            self.assertLessEqual(len(data), 192 * 1024)
            self.assertEqual(set(p['Backgrounds']), {'library.header','library.canvas'})
            self.assertEqual(p['Type']['Display'], 'serif')
            for icon in p['Icons'].values():
                self.assertTrue(base64.b64decode(icon, validate=True).startswith(b'\x89PNG'))
            with self.assertRaises(FileExistsError):
                build(d)
