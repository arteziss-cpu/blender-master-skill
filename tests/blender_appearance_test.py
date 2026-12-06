"""Blender integration: materials, provenance, no input-scene mutation, PNG masks."""
import sys, tempfile, json, hashlib
from pathlib import Path
import bpy
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from surface_toolkit import make_surface_material, audit_scene_materials
from reference_compare import compare_images
mat=make_surface_material("TEST_SurfaceLab", (0.25,0.01,0.02,1),roughness=0.18,coat=0.6,coat_roughness=0.12)
node=next(n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
assert abs(node.inputs["Metallic"].default_value)<1e-6
assert abs(node.inputs["Coat Roughness"].default_value-0.12)<1e-6
try:make_surface_material(mat.name,(1,0,0,1))
except ValueError:pass
else:raise AssertionError("Existing material must not be overwritten")
bpy.ops.mesh.primitive_cube_add()
obj=bpy.context.object;obj.data.materials.append(mat)
before=(len(bpy.data.objects),len(bpy.data.materials),node.inputs["Roughness"].default_value)
report=audit_scene_materials(bpy.context.scene)
assert report["visual_status"]=="UNVERIFIED"
assert any(m["name"]==mat.name for m in report["materials"])
assert before==(len(bpy.data.objects),len(bpy.data.materials),node.inputs["Roughness"].default_value)
group=bpy.data.node_groups.new('TEST_SurfaceGroup','ShaderNodeTree')
group.interface.new_socket(name='Shader',in_out='OUTPUT',socket_type='NodeSocketShader')
group_shader=group.nodes.new('ShaderNodeBsdfPrincipled')
image=bpy.data.images.new('TEST_RoughnessColorImage',width=2,height=2)
tex=group.nodes.new('ShaderNodeTexImage');tex.image=image
tex.image.colorspace_settings.name='sRGB'
group.links.new(tex.outputs['Color'],group_shader.inputs['Roughness'])
instance=mat.node_tree.nodes.new('ShaderNodeGroup');instance.node_tree=group
nested_report=audit_scene_materials(bpy.context.scene)
entry=next(m for m in nested_report['materials'] if m['name']==mat.name)
assert len(entry['principled'])==2, entry
assert any('TEST_RoughnessColorImage' in w for w in entry['warnings']),entry
with tempfile.TemporaryDirectory() as directory:
    d=Path(directory)
    image=bpy.data.images.new("TEST_Mask",width=2,height=2)
    image.pixels=[0,0,0,1, 1,1,1,1, 0,0,0,1, 1,1,1,1]
    image.filepath_raw=str(d/"a.png");image.file_format="PNG";image.save()
    image.filepath_raw=str(d/"b.png");image.save()
    ah=hashlib.sha256((d/"a.png").read_bytes()).hexdigest()
    bh=hashlib.sha256((d/"b.png").read_bytes()).hexdigest()
    reg={"confirmed":True,"reference_view":"front","render_view":"front","notes":"Same synthetic pixel grid","reference_sha256":ah,"render_sha256":bh}
    r=compare_images(d/"a.png",d/"b.png",reg,0.99,"dark")
    assert r["status"]=="PASS" and r["iou"]==1
    reg["render_sha256"]="0"*64
    assert compare_images(d/"a.png",d/"b.png",reg,0.99,"dark")["status"]=="UNVERIFIED"
print("BLENDER_APPEARANCE_TEST: PASS")
