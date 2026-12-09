import os
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'python')))
from physical_axes.config import DEFAULT, load, save

class XmlConfigTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'physical_axes.xml')
            conf = load(path)
            conf['optics']['ZP1_high']['sz'] = 41.25
            conf['plates']['Square']['caption'] = '12 x 12 mm & testing <XML>'
            save(path, conf)
            self.assertEqual(ET.parse(path).getroot().tag, 'physical_axes')
            new = load(path)
            self.assertEqual(new['optics']['ZP1_high']['sz'], 41.25)
            self.assertEqual(new['plates']['Square']['caption'], '12 x 12 mm & testing <XML>')

    def test_json_migration(self):
        import json
        with tempfile.TemporaryDirectory() as d:
            old = os.path.join(d, 'physical_axes.json')
            with open(old,'w') as f:
                json.dump(DEFAULT, f)
            path = os.path.join(d,'physical_axes.xml')
            data = load(path)
            self.assertEqual(data['plates']['Standard']['height'],15.5)
            self.assertTrue(os.path.isfile(path))

if __name__ == '__main__':
    unittest.main()
