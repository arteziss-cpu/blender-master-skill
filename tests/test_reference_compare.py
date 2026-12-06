"""Regression tests for reference masks; no Blender required."""
import math
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from reference_compare import compare_masks, assess

class ReferenceComparisonTests(unittest.TestCase):
    def test_identical_mask_and_explicit_registration_pass(self):
        result=compare_masks([0,1,0,1],[0,1,0,1],2,2)
        self.assertEqual(result["iou"],1)
        self.assertEqual(result["centroid_shift_fraction"],0)
        self.assertEqual(assess(result,True,0.99),"PASS")
    def test_shifted_parts_fail_even_with_same_total_area(self):
        result=compare_masks([1,0,1,0],[0,1,0,1],2,2)
        self.assertEqual(result["iou"],0)
        self.assertEqual(assess(result,True,0.9),"FAIL")
    def test_unregistered_or_no_threshold_never_passes(self):
        result=compare_masks([1],[1],1,1)
        self.assertEqual(assess(result,False,0.9),"UNVERIFIED")
        self.assertEqual(assess(result,True,None),"UNVERIFIED")
    def test_empty_silhouette_cannot_receive_perfect_score(self):
        with self.assertRaises(ValueError):compare_masks([0],[0],1,1)
    def test_invalid_dimensions_and_pixels(self):
        for a,b,w,h in [([1],[1],2,2),([1],[1],0,1),([float("nan")],[1],1,1)]:
            with self.subTest(w=w,h=h):
                with self.assertRaises(ValueError):compare_masks(a,b,w,h)
    def test_invalid_threshold(self):
        r=compare_masks([1],[1],1,1)
        for t in (-1,1.1,float("nan")):
            with self.assertRaises(ValueError):assess(r,True,t)
    def test_bbox_and_row_profile_are_reported(self):
        r=compare_masks([0,1,0,0,1,0],[0,1,0,0,1,0],3,2)
        self.assertEqual(r["reference"]["bbox_pixels"],[1,0,1,1])
        self.assertEqual(r["reference"]["row_widths_pixels"],[1,1])
        self.assertEqual(r["reference"]["area_pixels"],2)
if __name__=="__main__":unittest.main()
