import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'python')))
from physical_axes.core import rectangle_calibration, transform, max_roundtrip_error, homography
from physical_axes.config import DEFAULT, load, save, parse_number

class TestGeometry(unittest.TestCase):
    def test_rectangle(self):
        c = [(10,10),(110,10),(110,210),(10,210)]
        f,i = rectangle_calibration(c,11,15.5,-1.25,41)
        st,sz = transform(f,60,110)
        self.assertAlmostEqual(st,-1.25)
        self.assertAlmostEqual(sz,41)
        self.assertLess(max_roundtrip_error(f,i,[(12,33),(60,110),(99,195)]),1e-8)
    def test_plate_shift(self):
        c = [(0,0),(100,0),(100,100),(0,100)]
        f,_ = rectangle_calibration(c,12,12,0,41,plate_sz_offset=3.5)
        self.assertAlmostEqual(transform(f,50,50)[1],44.5)
    def test_reversed_sz(self):
        c = [(0,0),(100,0),(100,100),(0,100)]
        f,_ = rectangle_calibration(c,12,12,0,0,sz_positive_up=False)
        self.assertGreater(transform(f,50,100)[1],transform(f,50,0)[1])
    def test_projective_roundtrip(self):
        c = [(20,25),(310,45),(280,220),(33,240)]
        f,i = rectangle_calibration(c,12,12,2,45)
        self.assertLess(max_roundtrip_error(f,i,c+[(100,100)]),1e-7)
    def test_collinear_rejected(self):
        with self.assertRaises(ValueError):
            homography([(0,0),(1,0),(2,0),(3,0)],[(0,0),(1,0),(1,1),(0,1)])
    def test_locale_numeric(self):
        self.assertEqual(parse_number('41,25'),41.25)
        self.assertEqual(parse_number('41.25'),41.25)
    def test_defaults(self):
        self.assertEqual(DEFAULT['plates']['Standard']['height'],15.5)
        self.assertEqual(DEFAULT['plates']['In-operando']['dz'],3.5)
        self.assertEqual(DEFAULT['default_optics'],'ZP1_high')
    def test_save_reload(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,'config.json')
            cfg=load(path)
            cfg['optics']['ZP1_high']['sz']=41.25
            cfg['default_plate']='Square'
            save(path,cfg)
            loaded=load(path)
            self.assertEqual(loaded['optics']['ZP1_high']['sz'],41.25)
            self.assertEqual(loaded['default_plate'],'Square')

if __name__ == '__main__':
    unittest.main()
