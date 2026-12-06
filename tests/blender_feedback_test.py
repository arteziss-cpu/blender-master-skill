"""Blender-side regression checks; no user .blend opened or saved."""
from pathlib import Path
import sys
import bpy
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from qa_check import audit_objects

empty = audit_objects([])
assert empty["status"] == "FAIL", empty
assert empty["error_count"] > 0, empty

bpy.ops.mesh.primitive_cube_add()
a = bpy.context.object
bpy.ops.mesh.primitive_cube_add(location=(3,0,0))
b = bpy.context.object
report = audit_objects([a,b], max_tris=20, max_total_tris=20)
assert report["status"] == "FAIL", report
assert report["total_evaluated_triangles"] == 24, report
assert all(not item["errors"] for item in report["objects"]), report
assert audit_objects([a,b], max_total_tris=24)["error_count"] == 0
print("BLENDER_FEEDBACK_REGRESSION: PASS")

# An object shared by another scene must not be exported twice.
import json
import struct
import tempfile
from export_glb import export_collection
asset = bpy.data.collections.new('TEST_ExportScope')
bpy.context.scene.collection.children.link(asset)
for old in list(a.users_collection):
    old.objects.unlink(a)
asset.objects.link(a)
other_scene = bpy.data.scenes.new('TEST_OtherScene')
other_scene.collection.children.link(asset)
a.select_set(True, view_layer=other_scene.view_layers[0])
output = Path(tempfile.mkdtemp(prefix='blender-feedback-regression-')) / 'scope.glb'
export_collection(asset.name, str(output))
blob = output.read_bytes()
document = json.loads(blob[20:20+struct.unpack_from('<I',blob,12)[0]])
assert len(document['scenes']) == 1, document['scenes']
print('BLENDER_EXPORT_SCOPE: PASS')

# Exercise appearance diagnostics in the same isolated validation run.
import runpy
runpy.run_path(str(Path(__file__).with_name("blender_appearance_test.py")),run_name="__main__")

runpy.run_path(str(Path(__file__).with_name('blender_contour_test.py')),run_name='__main__')
