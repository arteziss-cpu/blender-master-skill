"""Closed, UV-mapped geometry and transaction preflight regression."""
import bpy,bmesh,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from build_from_contours import build_spec
from qa_check import audit_objects
col=bpy.data.collections.new('TEST_Contours');bpy.context.scene.collection.children.link(col)
f=[[-1,0],[1,0],[.7,2],[-.4,2]]
s=[[-.3,0],[.5,0],[.4,2],[-.2,2]]
objects,report=build_spec({'parts':[dict(name='TEST_Traced',front=f,side=s,levels=6,segments=16)]},col)
q=audit_objects(objects,closed_mesh=True,require_uv=True)
assert q['error_count']==0,q
bm=bmesh.new();bm.from_mesh(objects[0].data)
assert all(e.is_manifold for e in bm.edges)
assert bm.calc_volume()>0
assert all(face.calc_area()>1e-10 for face in bm.faces)
bm.free()
for face in objects[0].data.polygons:
    coords=[objects[0].data.uv_layers.active.data[i].uv for i in face.loop_indices]
    area=abs(sum(a.x*b.y-b.x*a.y for a,b in zip(coords,coords[1:]+coords[:1])))/2
    assert area>1e-10,('Collapsed UV',face.index)
    if face.index==0:assert all(.049<=c.x<=.451 and .649<=c.y<=.951 for c in coords)
    elif face.index==len(objects[0].data.polygons)-1:assert all(.549<=c.x<=.951 and .649<=c.y<=.951 for c in coords)
    else:assert all(.024<=c.x<=.976 and .024<=c.y<=.576 for c in coords)
before=set(bpy.data.objects)
try:build_spec({'parts':[dict(name='TEST_AtomicGood',front=f,side=s),dict(name='TEST_Bad',front=f,side=[[0,0],[1,0],[1,3],[0,3]])]},col)
except ValueError:pass
else:raise AssertionError('Invalid second part accepted')
assert set(bpy.data.objects)==before,'Preflight created partial geometry'
print('BLENDER_CONTOUR_RECONSTRUCTION: PASS')

# Failed QA retains diagnostics and blocks delivery export.
import tempfile,json
import qa_check,build_from_contours
out=Path(tempfile.mkdtemp(prefix='contour-qa-'))
spec=out/'spec.json';spec.write_text(json.dumps({'parts':[dict(name='TEST_QAFailure',front=f,side=s)]}))
original_audit=qa_check.audit_objects;original_argv=sys.argv[:]
try:
    qa_check.audit_objects=lambda *args,**kwargs:dict(error_count=1,status='FAIL')
    sys.argv=['blender','--','--spec',str(spec),'--output',str(out/'result')]
    try:build_from_contours.main()
    except RuntimeError as error:assert 'QA failed' in str(error)
    else:raise AssertionError('QA failure did not stop export')
    assert (out/'result'/'qa.json').is_file()
    assert not (out/'result'/'contours.glb').exists()
finally:
    qa_check.audit_objects=original_audit;sys.argv=original_argv
print('BLENDER_CONTOUR_QA_GATE: PASS')
