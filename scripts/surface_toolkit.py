"""Version-aware surface creation and read-only appearance diagnostics inside Blender."""
import argparse
import json
import math
from pathlib import Path
import sys

def make_surface_material(name,base_color,roughness=0.3,metallic=0,coat=0,coat_roughness=0.15,ior=1.45):
    """New material only. base_color is scene-linear RGBA; never pass sRGB samples unconverted."""
    import bpy
    if bpy.data.materials.get(name):raise ValueError("Material already exists: "+name)
    for label,v in (("roughness",roughness),("metallic",metallic),("coat",coat),("coat_roughness",coat_roughness)):
        if not isinstance(v,(int,float)) or not math.isfinite(v) or not 0<=v<=1:raise ValueError("Invalid "+label)
    if len(base_color)!=4 or any(not math.isfinite(v) or not 0<=v<=1 for v in base_color):raise ValueError("Expected linear RGBA in [0,1]")
    if not math.isfinite(ior) or ior<1:raise ValueError("IOR must be finite and >=1")
    mat=bpy.data.materials.new(name);mat.use_nodes=True
    node=next(n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    fields=[(("Base Color",),base_color),(("Metallic",),metallic),(("Roughness",),roughness),
            (("IOR",),ior),(("Coat Weight","Clearcoat"),coat),(("Coat Roughness","Clearcoat Roughness"),coat_roughness)]
    for aliases,value in fields:
        socket=next((node.inputs.get(a) for a in aliases if node.inputs.get(a) is not None),None)
        if socket is None:
            bpy.data.materials.remove(mat)
            raise RuntimeError("Unsupported Principled socket: "+"/".join(aliases))
        socket.default_value=value
    mat.diffuse_color=base_color
    return mat

def _serialize(value):
    if isinstance(value,(int,float,str,bool)):return value
    try:return list(value)
    except TypeError:return str(value)

def _upstream_images(socket):
    seen=set();images={}
    def visit(node):
        if node.as_pointer() in seen:return
        seen.add(node.as_pointer())
        if node.type=="TEX_IMAGE" and node.image:images[node.image.name]=node.image
        for s in node.inputs:
            for link in s.links:visit(link.from_node)
    for link in socket.links:visit(link.from_node)
    return list(images.values())

def _walk_nodes(tree,prefix='',ancestors=()):
    if tree.as_pointer() in ancestors:return
    ancestors=ancestors+(tree.as_pointer(),)
    for node in tree.nodes:
        path=prefix+node.name
        yield path,node
        if node.type=='GROUP' and node.node_tree:
            yield from _walk_nodes(node.node_tree,path+'/',ancestors)

def audit_scene_materials(scene,collection=None):
    """Record all used node graphs; warnings are diagnostics, never artistic certification."""
    import bpy
    objects=list(collection.all_objects if collection else scene.objects)
    materials={slot.material.name:slot.material for obj in objects for slot in obj.material_slots if slot.material}
    result={"blender_version":bpy.app.version_string,"scope_collection":collection.name if collection else None,
            "render_engine":scene.render.engine,"view_transform":scene.view_settings.view_transform,
            "look":scene.view_settings.look,"exposure":scene.view_settings.exposure,
            "gamma":scene.view_settings.gamma,"visual_status":"UNVERIFIED","materials":[]}
    data_inputs={"Roughness","Metallic","Normal","Coat Normal","Coat Roughness","Coat Weight"}
    for name,mat in sorted(materials.items()):
        entry={"name":name,"principled":[],"warnings":[]}
        if not mat.use_nodes or not mat.node_tree:
            entry["warnings"].append("No node graph; inspect runtime material")
        else:
            for path,node in _walk_nodes(mat.node_tree):
                if node.type=='GROUP':
                    entry['warnings'].append(path+': grouped shader values across interfaces are not evaluated; inspect group wiring')
                if node.type!="BSDF_PRINCIPLED":continue
                record={"node":path,"inputs":{}}
                for s in node.inputs:
                    if s.name not in data_inputs|{"Base Color","IOR","Transmission Weight","Emission Color","Emission Strength","Alpha","Anisotropic IOR Level"}:continue
                    images=_upstream_images(s)
                    info={"linked":s.is_linked,"default":_serialize(s.default_value),
                          "images":[{"name":im.name,"path":im.filepath,"color_space":im.colorspace_settings.name,
                                     "source":im.source,"packed":bool(im.packed_file)} for im in images]}
                    record["inputs"][s.name]=info
                    if s.name in data_inputs:
                        for im in images:
                            if im.colorspace_settings.name not in {"Non-Color","Raw"}:
                                entry["warnings"].append(s.name+": upstream color-managed image "+im.name+"; inspect conversion/graph intent")
                entry["principled"].append(record)
            if not entry["principled"]:entry["warnings"].append("Custom shader: inspect visually and validate export")
        entry["interpretation"]="Principled nodes recursively inventoried, including disconnected ones; linked defaults are not evaluated values. Group-interface data flow requires manual review."
        result["materials"].append(entry)
    return result

def main():
    import bpy
    args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--collection");p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(args)
    collection=bpy.data.collections.get(a.collection) if a.collection else None
    if a.collection and collection is None:raise ValueError("Collection not found")
    result=audit_scene_materials(bpy.context.scene,collection)
    with a.output.open("x",encoding="utf-8") as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print("APPEARANCE_AUDIT: RECORDED; visual_status=UNVERIFIED")
if __name__=="__main__":main()
