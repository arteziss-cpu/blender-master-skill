"""Geometric reconstruction must use measured constraints, not guessed primitive bounds."""
import math,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from contour_reconstruction import loft_profiles, solve_landmark, pixel_outline, validate_polygon

class ContourTests(unittest.TestCase):
    def test_rectangular_profiles_control_dimensions(self):
        front=[(-1,0),(1,0),(1,3),(-1,3)]
        side=[(-0.4,0),(0.6,0),(0.6,3),(-0.4,3)]
        r=loft_profiles(front,side,levels=7,segments=16,exponent=4)
        v=r["vertices"];self.assertAlmostEqual(max(p[0] for p in v),1)
        self.assertAlmostEqual(min(p[1] for p in v),-.4)
        self.assertAlmostEqual(max(p[1] for p in v),.6)
        self.assertEqual(len(r["sections"]),7)
        self.assertTrue(all(len(set(f))==len(f) for f in r["faces"]))
    def test_varying_flared_profile_and_asymmetry(self):
        r=loft_profiles([(-.8,0),(.9,0),(.4,2),(-.3,2)],[(-.2,0),(.6,0),(.5,2),(-.1,2)],levels=3,segments=16)
        a,b=r["sections"][0],r["sections"][-1]
        self.assertAlmostEqual(a["x_max"]-a["x_min"],1.7)
        self.assertAlmostEqual(b["x_max"]-b["x_min"],.7)
    def test_self_intersection_and_nonfinite_rejected(self):
        for polygon in [[(0,0),(1,1),(0,1),(1,0)],[(0,0),(1,0),(1,float("nan"))]]:
            with self.assertRaises(ValueError):validate_polygon(polygon)
    def test_multiple_scanline_intervals_are_not_silently_filled(self):
        fork=[(-2,0),(-1,0),(-1,2),(1,2),(1,0),(2,0),(2,3),(-2,3)]
        with self.assertRaises(ValueError):loft_profiles(fork,[(-1,0),(1,0),(1,3),(-1,3)],levels=7)
    def test_mismatched_height_requires_calibration(self):
        with self.assertRaises(ValueError):loft_profiles([(-1,0),(1,0),(1,2),(-1,2)],[(-1,0),(1,0),(1,3),(-1,3)])
    def test_pixel_mapping_records_origin_scale_axis(self):
        r=pixel_outline([(100,200),(120,180)],origin=(110,200),pixels_per_unit=10)
        self.assertEqual(r,[[-1,0],[1,2]])
    def test_landmark_from_two_views_and_residuals(self):
        views=[{"u":[1,0,0],"v":[0,0,1],"xy":[2,4]},{"u":[0,1,0],"v":[0,0,1],"xy":[3,4]}]
        r=solve_landmark(views)
        for got,want in zip(r["point"],[2,3,4]):self.assertAlmostEqual(got,want)
        self.assertAlmostEqual(r["rms_residual"],0)
    def test_inconsistent_views_report_residual_not_fake_exact(self):
        r=solve_landmark([{"u":[1,0,0],"v":[0,0,1],"xy":[2,4]},{"u":[0,1,0],"v":[0,0,1],"xy":[3,6]}])
        self.assertAlmostEqual(r["point"][2],5);self.assertGreater(r["rms_residual"],0)
    def test_one_view_depth_is_underdetermined(self):
        with self.assertRaises(ValueError):solve_landmark([{"u":[1,0,0],"v":[0,0,1],"xy":[2,4]}])
    def test_invalid_loft_resolution_and_solver_values(self):
        f=[(-1,0),(1,0),(1,2),(-1,2)]
        for kw in ({"levels":1},{"segments":5},{"exponent":0}):
            with self.assertRaises(ValueError):loft_profiles(f,f,**kw)
        with self.assertRaises(ValueError):pixel_outline([(1,2)],origin=(0,0),pixels_per_unit=0)
    def test_step_cannot_silently_become_taper(self):
        with self.assertRaises(ValueError):loft_profiles([(0,0),(2,0),(2,1),(1,1),(1,2),(0,2)],[(0,0),(1,0),(1,2),(0,2)],levels=3)
    def test_extreme_exponent_rejected(self):
        f=[(0,0),(1,0),(1,1),(0,1)]
        with self.assertRaises(ValueError):loft_profiles(f,f,exponent=1e-320)
    def test_weight_scale_invariant(self):
        for w in [1e-12,1,1e12]:
            r=solve_landmark([{'u':[1,0,0],'v':[0,0,1],'xy':[2,4],'weight':w},{'u':[0,1,0],'v':[0,0,1],'xy':[3,4],'weight':w}])
            for a,b in zip(r['point'],[2,3,4]):self.assertAlmostEqual(a,b)
if __name__=="__main__":unittest.main()
