"""Blender adapter for contour_reconstruction. Data is JSON, never executable code."""
import json,sys
from pathlib import Path
from contour_reconstruction import loft_profiles

def build_spec(spec,collection):
    import bpy,bmesh
    if not isinstance(spec,dict) or not isinstance(spec.get('parts'),list) or not spec['parts']:raise ValueError('Nonempty parts required')
    prepared=[];names=set()
    for part in spec['parts']:
        name=part['name']
        if not isinstance(name,str) or not name or name in names or name in bpy.data.objects:raise ValueError('Unique new object names required')
        names.add(name)
        geometry=loft_profiles(part['front'],part['side'],levels=part.get('levels',16),segments=part.get('segments',32),exponent=part.get('exponent',2))
        color=part.get('color',[.25,.1,.4,1])
        if len(color)!=4 or any(not isinstance(c,(int,float)) or not 0<=c<=1 for c in color):raise ValueError('Linear RGBA in 0..1 required')
        prepared.append((part,geometry,color))
    objects=[];reports=[]
    for part,g,color in prepared:
        me=bpy.data.meshes.new(part['name']);me.from_pydata(g['vertices'],[],g['faces']);me.update()
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
        ob=bpy.data.objects.new(part['name'],me);collection.objects.link(ob)
        mat=bpy.data.materials.new('MAT_'+part['name']);mat.use_nodes=True;mat.diffuse_color=color
        mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=color
        me.materials.append(mat)
        # Deterministic cylindrical UVs; seam faces unwrap locally across U=1.
        uv=me.uv_layers.new(name='ContourUV');lo=g['sections'][0]['z'];hi=g['sections'][-1]['z'];n=part.get('segments',32)
        for face in me.polygons:
            ids=[me.loops[i].vertex_index for i in face.loop_indices];us=[(i%n)/n for i in ids]
            if max(us)-min(us)>.5:us=[u+1 if u<.5 else u for u in us]
            for li,i,u in zip(face.loop_indices,ids,us):
                if face.index in (0,len(me.polygons)-1):
                    section=g['sections'][0 if face.index==0 else -1];co=me.vertices[i].co
                    uv.data[li].uv=((.05 if face.index==0 else .55)+.4*(co.x-section['x_min'])/(section['x_max']-section['x_min']),.65+.30*(co.y-section['y_min'])/(section['y_max']-section['y_min']))
                else:uv.data[li].uv=(.025+.95*u,.025+.55*(me.vertices[i].co.z-lo)/(hi-lo))
        ob['construction']='dual_profile_loft';ob['reference_status']=spec.get('projection_status','UNVERIFIED')
        objects.append(ob);reports.append(dict(name=ob.name,sections=g['sections'],assumptions=g['assumptions']))
    return objects,reports

def main():
    import argparse,bpy
    p=argparse.ArgumentParser();p.add_argument('--spec',required=True);p.add_argument('--output',required=True)
    a=p.parse_args(sys.argv[sys.argv.index('--')+1:]);out=Path(a.output)
    if out.exists():raise ValueError('Output must be a new directory')
    spec=json.loads(Path(a.spec).read_text(encoding='utf-8-sig'))
    col=bpy.data.collections.new('ASSET_Contours');bpy.context.scene.collection.children.link(col)
    objects,report=build_spec(spec,col);out.mkdir(parents=True)
    from qa_check import audit_objects
    qa=audit_objects(objects,closed_mesh=True,require_uv=True)
    (out/'construction.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    (out/'qa.json').write_text(json.dumps(qa,indent=2),encoding='utf8')
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'contours.blend'))
    if qa['error_count']:raise RuntimeError('QA failed; diagnostics saved, GLB not exported')
    from export_glb import export_collection
    export_collection(col.name,str(out/'contours.glb'))
if __name__=='__main__':main()
