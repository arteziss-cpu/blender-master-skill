"""Technical mesh audit for Blender Master Skill.

Run inside Blender:
  blender -b asset.blend --python qa_check.py -- --collection ASSET_Name --closed-mesh
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import bpy
import bmesh
from mathutils import Vector


def _connected_components(bm):
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    adjacency = {v.index: set() for v in bm.verts}
    for edge in bm.edges:
        a, b = edge.verts[0].index, edge.verts[1].index
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen = set()
    components = 0
    for start in adjacency:
        if start in seen:
            continue
        components += 1
        stack = [start]
        seen.add(start)
        while stack:
            current = stack.pop()
            for neighbor in adjacency[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
    return components


def audit_object(obj, closed_mesh=False, require_uv=False, max_tris=None, area_epsilon=1e-12):
    result = {
        'name': obj.name,
        'type': obj.type,
        'errors': [],
        'warnings': [],
    }
    if obj.type != 'MESH':
        result['warnings'].append('not a mesh object; geometry checks skipped')
        return result

    mesh = obj.data
    result['vertices'] = len(mesh.vertices)
    result['edges'] = len(mesh.edges)
    result['faces'] = len(mesh.polygons)
    result['materials'] = len([m for m in mesh.materials if m is not None])
    result['uv_layers'] = len(mesh.uv_layers)
    result['location'] = [round(float(v), 6) for v in obj.location]
    result['rotation_euler'] = [round(float(v), 6) for v in obj.rotation_euler]
    result['scale'] = [round(float(v), 6) for v in obj.scale]

    if not mesh.vertices or not mesh.polygons:
        result['errors'].append('empty mesh or mesh has no faces')

    bad_coords = 0
    for vertex in mesh.vertices:
        if not all(math.isfinite(float(c)) for c in vertex.co):
            bad_coords += 1
    result['non_finite_vertices'] = bad_coords
    if bad_coords:
        result['errors'].append('mesh contains non-finite vertex coordinates')

    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        bm.verts.ensure_lookup_table()
        bm.edges.ensure_lookup_table()
        bm.faces.ensure_lookup_table()
        result['loose_vertices'] = sum(1 for v in bm.verts if len(v.link_edges) == 0)
        result['wire_edges'] = sum(1 for e in bm.edges if e.is_wire)
        result['boundary_edges'] = sum(1 for e in bm.edges if e.is_boundary)
        result['non_manifold_edges'] = sum(1 for e in bm.edges if not e.is_manifold and not e.is_wire)
        result['zero_area_faces'] = sum(1 for f in bm.faces if f.calc_area() <= area_epsilon)
        result['connected_components'] = _connected_components(bm)
    finally:
        bm.free()

    if result['loose_vertices']:
        result['warnings'].append('loose vertices found')
    if result['zero_area_faces']:
        result['errors'].append('zero-area faces found')
    if closed_mesh and (result['boundary_edges'] or result['non_manifold_edges'] or result['wire_edges']):
        result['errors'].append('closed-mesh check failed: boundary/non-manifold/wire edges exist')
    elif result['boundary_edges'] or result['non_manifold_edges']:
        result['warnings'].append('open or non-manifold edges exist; confirm this is intentional')
    if require_uv and result['uv_layers'] == 0:
        result['errors'].append('UV layer required but none found')
    if result['materials'] == 0:
        result['warnings'].append('no material assigned')
    if any(abs(float(s) - 1.0) > 1e-4 for s in obj.scale):
        result['warnings'].append('object scale is not applied (review export transform)')
    if '.00' in obj.name:
        result['warnings'].append('possible auto-suffixed duplicate object name')

    depsgraph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(depsgraph)
    evaluated_mesh = None
    try:
        evaluated_mesh = evaluated.to_mesh()
        evaluated_mesh.calc_loop_triangles()
        result['evaluated_triangles'] = len(evaluated_mesh.loop_triangles)
    except Exception as exc:
        result['warnings'].append('could not calculate evaluated triangle count: ' + str(exc))
    finally:
        if evaluated_mesh is not None:
            evaluated.to_mesh_clear()

    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    if corners:
        result['world_bounds'] = {
            'min': [round(min(v[i] for v in corners), 6) for i in range(3)],
            'max': [round(max(v[i] for v in corners), 6) for i in range(3)],
            'size': [round(max(v[i] for v in corners) - min(v[i] for v in corners), 6) for i in range(3)],
        }
    if max_tris is not None and result.get('evaluated_triangles', 0) > max_tris:
        result['errors'].append('triangle budget exceeded: {} > {}'.format(result['evaluated_triangles'], max_tris))
    return result


def audit_objects(objects, closed_mesh=False, require_uv=False, max_tris=None, max_total_tris=None):
    object_reports = [audit_object(o, closed_mesh, require_uv, max_tris) for o in objects]
    collection_errors = []
    if not object_reports or not any(r['type'] == 'MESH' for r in object_reports):
        collection_errors.append('no mesh objects to audit')
    total_triangles = sum(r.get('evaluated_triangles', 0) for r in object_reports)
    if any(r['type'] == 'MESH' and 'evaluated_triangles' not in r for r in object_reports):
        collection_errors.append('evaluated triangle count unavailable for one or more meshes')
    if max_total_tris is not None and total_triangles > max_total_tris:
        collection_errors.append('collection triangle budget exceeded: {} > {}'.format(total_triangles, max_total_tris))
    errors = sum(len(r['errors']) for r in object_reports) + len(collection_errors)
    warnings = sum(len(r['warnings']) for r in object_reports)
    return {
        'blender_version': bpy.app.version_string,
        'objects_checked': len(object_reports),
        'total_evaluated_triangles': total_triangles,
        'collection_errors': collection_errors,
        'error_count': errors,
        'warning_count': warnings,
        'status': 'FAIL' if errors else ('PASS_WITH_WARNINGS' if warnings else 'PASS'),
        'objects': object_reports,
    }


def _parse_args():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    parser = argparse.ArgumentParser(description='Audit Blender mesh assets')
    parser.add_argument('--collection', default=None, help='Collection name; defaults to all scene mesh objects')
    parser.add_argument('--closed-mesh', action='store_true', help='Require closed manifold meshes')
    parser.add_argument('--require-uv', action='store_true', help='Require at least one UV layer')
    parser.add_argument('--max-tris', type=int, default=None, help='Maximum evaluated triangles per object')
    parser.add_argument('--max-total-tris', type=int, default=None, help='Maximum evaluated triangles across the collection')
    parser.add_argument('--output', default=None, help='Optional JSON report path')
    return parser.parse_args(argv)


def main():
    args = _parse_args()
    if args.collection:
        collection = bpy.data.collections.get(args.collection)
        if collection is None:
            raise SystemExit('Collection not found: ' + args.collection)
        objects = [o for o in collection.all_objects if o.type == 'MESH']
    else:
        objects = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    report = audit_objects(objects, args.closed_mesh, args.require_uv, args.max_tris, args.max_total_tris)
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as handle:
            handle.write(rendered + '\n')
    if report['error_count']:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
