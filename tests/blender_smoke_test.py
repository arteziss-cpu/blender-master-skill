"""Run inside Blender to smoke-test helpers, QA, and GLB export."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path
import bpy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from asset_helpers import get_collection, make_principled_material, add_tapered_tube
from qa_check import audit_objects
from export_glb import export_collection

# Isolated temporary test collection; no user project file is opened or saved.
collection = get_collection('TEST_BlenderMaster_Smoke')
mat = make_principled_material('MAT_Test_Smoke', (0.2, 0.5, 0.8, 1), roughness=0.35, coat=0.15)
obj = add_tapered_tube(
    'GEO_Test_TaperedTube',
    [(0, 0, 0), (0, 0, 1), (0.25, 0, 2)],
    [0.25, 0.16, 0.05],
    sides=8,
    material=mat,
    collection=collection,
)
report = audit_objects([obj], closed_mesh=True, require_uv=False, max_tris=1000)
assert report['error_count'] == 0, report

output = Path(tempfile.gettempdir()) / 'blender_master_smoke_test.glb'
export_result = export_collection(collection.name, str(output), export_animations=False)
assert output.exists() and output.stat().st_size > 0, export_result
print('BLENDER_SMOKE_TEST: PASS')
print('QA:', report['status'])
print('GLB:', export_result)
