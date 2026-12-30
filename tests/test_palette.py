"""Check the package against LightStack's fixed foreground colors."""
import json
from pathlib import Path
import unittest

PLUGIN = Path(__file__).resolve().parents[1] / 'plugin'


def luminance(color):
    def linear(channel):
        c = channel / 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return sum(k * linear(c) for k, c in zip((.2126, .7152, .0722), bytes.fromhex(color[1:])))


def ratio(a, b):
    low, high = sorted([luminance(a), luminance(b)])
    return (high + .05) / (low + .05)


class TestTheme(unittest.TestCase):
    def setUp(self):
        self.data = (PLUGIN / 'theme.json').read_bytes()
        self.theme = json.loads(self.data)

    def test_scope(self):
        self.assertEqual([p.name for p in PLUGIN.iterdir()], ['theme.json'])
        self.assertLessEqual(len(self.data), 16384)
        self.assertEqual(set(self.theme), {'schemaVersion','id','version','hostApi','required','permissions','contributes'})
        self.assertEqual(self.theme['schemaVersion'], 1)
        self.assertEqual(self.theme['id'], 'org.lightstack.palette')
        self.assertEqual(self.theme['hostApi'], '>=1.0.0 <2.0.0')
        self.assertEqual(self.theme['required'], ['theme.palette'])
        self.assertEqual(self.theme['permissions'], [])
        self.assertRegex(self.theme['version'], r'^\d+\.\d+\.\d+$')

    def test_contrast(self):
        modes = self.theme['contributes']
        self.assertEqual(set(modes), {'light', 'dark'})
        for mode, body, muted, label in [
            ('light', '#1A2D39', '#516774', '#FFFFFF'),
            ('dark', '#E8EEF0', '#ABBCC6', '#092424'),
        ]:
            colors = modes[mode]
            self.assertEqual(set(colors), {'background', 'surface', 'accent'})
            for c in colors.values():
                self.assertRegex(c, r'^#[0-9A-F]{6}$')
            checks = [ratio(colors['accent'], label)]
            for panel in ('background', 'surface'):
                for fg in (body, muted, colors['accent']):
                    checks.append(ratio(colors[panel], fg))
            print(mode, 'minimum contrast', round(min(checks), 2))
            self.assertGreaterEqual(min(checks), 4.5)


if __name__ == '__main__':
    unittest.main()
