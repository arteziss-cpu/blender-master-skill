"""Worker run by feedback_pipeline.py in a fresh Blender process."""
from __future__ import annotations
import json
import math
import os
from pathlib import Path
import runpy
import sys
import traceback

sys.dont_write_bytecode = True
import bpy
from mathutils import Vector
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from qa_check import audit_objects
from export_glb import export_collection

def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def render_views(collection, run_dir):
    meshes = [o for o in collection.all_objects if o.type == "MESH"]
    depsgraph = bpy.context.evaluated_depsgraph_get()
    corners = [o.matrix_world @ Vector(c) for o in meshes for c in o.evaluated_get(depsgraph).bound_box]
    lower = Vector(tuple(min(c[i] for c in corners) for i in range(3)))
    upper = Vector(tuple(max(c[i] for c in corners) for i in range(3)))
    center = (lower + upper) / 2
    size = max((upper-lower).length, 0.1)
    # A separate scene keeps presentation objects out of the source and export.
    scene = bpy.data.scenes.new("FEEDBACK_Presentation")
    scene.collection.children.link(collection)
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 12
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    world = bpy.data.worlds.new("FEEDBACK_World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.16,0.16,0.16,1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5
    scene.world = world
    for index, direction in enumerate(((1,-2,3),(-2,-1,1),(0,2,2))):
        data = bpy.data.lights.new("FEEDBACK_Light_" + str(index), "AREA")
        data.energy = size*size*45
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(data.name, data)
        scene.collection.objects.link(obj)
        obj.location = center + Vector(direction)*size
        obj.rotation_euler = (center-obj.location).to_track_quat("-Z","Y").to_euler()
    camera_data = bpy.data.cameras.new("FEEDBACK_Camera")
    camera = bpy.data.objects.new(camera_data.name, camera_data)
    scene.collection.objects.link(camera)
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = size*1.12
    camera_data.clip_start = max(size/10000, 0.001)
    camera_data.clip_end = size*100
    scene.camera = camera
    views = {"front":(0,-1,0.15), "side":(1,0,0.15),
             "back":(0,1,0.15), "three_quarter":(1,-1,0.65)}
    for name, direction in views.items():
        camera.location = center + Vector(direction).normalized()*size*3
        camera.rotation_euler = (center-camera.location).to_track_quat("-Z","Y").to_euler()
        target = run_dir/"renders"/(name+".png")
        scene.render.filepath = str(target)
        bpy.ops.render.render(write_still=True, scene=scene.name)
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError("Render is missing: " + name)

def verify_glb(path, expected_triangles):
    before = set(bpy.data.objects)
    result = bpy.ops.import_scene.gltf(filepath=str(path))
    if "FINISHED" not in result:
        raise RuntimeError("GLB reimport failed")
    imported = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    if not imported:
        raise RuntimeError("GLB has no imported meshes")
    triangles = 0
    for obj in imported:
        obj.data.calc_loop_triangles()
        triangles += len(obj.data.loop_triangles)
    if triangles != expected_triangles:
        raise RuntimeError("GLB triangle mismatch: " + str(triangles) + " != " + str(expected_triangles))
    return {"status": "VERIFIED", "mesh_objects": len(imported), "triangles": triangles,
            "scope": "Reimport and triangle count; materials/scale/animation require review"}

def main():
    run_dir = Path(os.environ["FEEDBACK_RUN_DIR"]).resolve()
    job = json.loads((run_dir/"job.json").read_text(encoding="utf-8"))
    result = {"execution":"RUNNING", "qa":"NOT_RUN", "export":"NOT_RUN",
              "renders":"NOT_GENERATED", "blender_version":bpy.app.version_string}
    stage = "load"
    try:
        if job.get("blend"):
            bpy.ops.wm.open_mainfile(filepath=job["blend"], load_ui=False, use_scripts=False)
        if job.get("script"):
            stage = "modeling"
            sys.argv = [job["script"]]
            runpy.run_path(job["script"], run_name="__main__")
        stage = "qa"
        collection = bpy.data.collections.get(job["collection"])
        if collection is None:
            raise ValueError("Collection not found: " + job["collection"])
        meshes = [o for o in collection.all_objects if o.type == "MESH"]
        qa = audit_objects(meshes, closed_mesh=job.get("closed_mesh",False),
                           require_uv=job.get("require_uv",False), max_tris=job.get("max_tris"),
                           max_total_tris=job.get("max_total_tris"))
        write_json(run_dir/"qa_report.json", qa)
        result["qa"] = qa["status"]
        stage = "save_source"
        bpy.ops.wm.save_as_mainfile(filepath=str(run_dir/"artifacts"/"source.blend"), copy=True)
        if qa["error_count"]:
            raise RuntimeError("Technical QA failed: " + str(qa["error_count"]) + " error(s)")
        stage = "render"
        if job.get("render", True):
            render_views(collection, run_dir)
            result["renders"] = "GENERATED"
        else:
            result["renders"] = "NOT_REQUESTED"
        stage = "export"
        if job.get("export", True):
            target = run_dir/"artifacts"/"asset.glb"
            exported = export_collection(collection.name, str(target))
            verification = verify_glb(target, qa["total_evaluated_triangles"])
            result["export"] = verification["status"]
            result["export_details"] = {**exported, **verification}
        else:
            result["export"] = "NOT_REQUESTED"
        result["execution"] = "COMPLETED"
    except BaseException as exc:
        result["execution"] = "FAILED"
        write_json(run_dir/"errors.json", [{"stage":stage, "type":type(exc).__name__,
                                            "message":str(exc), "traceback":traceback.format_exc()}])
        traceback.print_exc()
    finally:
        write_json(run_dir/"worker_result.json", result)
    if result["execution"] != "COMPLETED":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
