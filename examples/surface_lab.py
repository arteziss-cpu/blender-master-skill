"""Standalone neutral material laboratory; never opens or modifies an existing asset."""
import argparse, json, math, sys
from pathlib import Path
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from asset_helpers import add_tapered_tube
from surface_toolkit import make_surface_material, audit_scene_materials

def aim(obj,point):
    obj.rotation_euler=(Vector(point)-obj.location).to_track_quat("-Z","Y").to_euler()

def build(output):
    output=Path(output)
    if output.exists():raise ValueError("Choose a new output directory; preserving existing files")
    if bpy.data.filepath:raise ValueError("Use factory-startup; do not replace an open asset")
    output.mkdir(parents=True)
    scene=bpy.context.scene
    # Dedicated fresh scene: no user collections are cleared.
    scene=bpy.data.scenes.new("Surface_Laboratory")
    bpy.context.window.scene=scene
    coll=bpy.data.collections.new("LAB_Samples");scene.collection.children.link(coll)
    samples=[("Matte",0.65,0,0.15),("Gloss",0.19,0,0.15),("Coated",0.19,0.65,0.1)]
    for index,(name,roughness,coat,coat_roughness) in enumerate(samples):
        mat=make_surface_material("LAB_"+name,(0.32,0.008,0.015,1),roughness=roughness,coat=coat,coat_roughness=coat_roughness)
        points=[];radii=[]
        for j in range(65):
            t=j/64
            points.append((index*2.5-2.5+0.5*math.sin(t*math.pi*2),0.32*math.cos(t*math.pi*2),0.3+t*3.0))
            radii.append(0.4*(1-0.7*t))
        add_tapered_tube("LAB_"+name,points,radii,sides=32,material=mat,collection=coll)
    world=bpy.data.worlds.new("LAB_NeutralWorld");world.use_nodes=True
    world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.16,0.16,0.16,1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.35;scene.world=world
    for name,loc,power,size,size_y in [("Broad",(-4,-4,6),850,4,4),("Strip",(4,-2,4),700,0.6,4),("Rim",(0,3,4),600,3,3)]:
        data=bpy.data.lights.new("LAB_"+name,"AREA");data.energy=power;data.shape="RECTANGLE";data.size=size;data.size_y=size_y
        obj=bpy.data.objects.new(data.name,data);scene.collection.objects.link(obj);obj.location=loc;aim(obj,(0,0,1.7))
    data=bpy.data.cameras.new("LAB_Camera");camera=bpy.data.objects.new("LAB_Camera",data);scene.collection.objects.link(camera)
    camera.location=(6,-13,7);aim(camera,(0,0,1.7));data.type="ORTHO";data.ortho_scale=9.0;scene.camera=camera
    scene.render.engine="CYCLES";scene.cycles.device="CPU";scene.cycles.samples=24
    scene.render.resolution_x=768;scene.render.resolution_y=480;scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG";scene.view_settings.view_transform="Khronos PBR Neutral"
    scene.view_settings.exposure=0;scene.view_settings.gamma=1
    report=audit_scene_materials(scene,coll)
    report["samples_left_to_right"]=[{"name":n,"roughness":r,"coat":c,"coat_roughness":cr} for n,r,c,cr in samples]
    (output/"appearance_audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    scene.render.filepath=str(output/"surface_lab.png")
    bpy.ops.wm.save_as_mainfile(filepath=str(output/"surface_lab.blend"))
    bpy.ops.render.render(write_still=True)
    print("SURFACE_LAB: COMPLETE "+str(output))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    build(a.output_dir)
