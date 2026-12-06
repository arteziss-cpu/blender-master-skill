"""Reusable geometry and material helpers for Blender Master Skill.

Run/import this module inside Blender's Python environment.
"""
from __future__ import annotations

import math
import bpy
import bmesh
from mathutils import Vector


def get_collection(name: str, parent=None):
    """Return an existing collection or create and link it."""
    collection = bpy.data.collections.get(name)
    if collection is None:
        collection = bpy.data.collections.new(name)
    if parent is None:
        parent = bpy.context.scene.collection
    if collection.name not in parent.children:
        parent.children.link(collection)
    return collection


def link_object(obj, collection=None):
    """Link an object to a target collection without duplicating links."""
    collection = collection or bpy.context.collection
    if collection is None:
        collection = bpy.context.scene.collection
    if obj.name not in collection.objects:
        collection.objects.link(obj)
    return obj


def _set_socket(node, aliases, value):
    """Set the first matching shader input socket; return its actual name."""
    for alias in aliases:
        socket = node.inputs.get(alias)
        if socket is not None:
            socket.default_value = value
            return socket.name
    return None


def make_principled_material(
    name: str,
    base_color=(0.8, 0.8, 0.8, 1.0),
    metallic=0.0,
    roughness=0.45,
    ior=1.45,
    coat=0.0,
    emission_color=None,
    emission_strength=0.0,
):
    """Create/update a Principled BSDF material with version-tolerant sockets."""
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    principled = next((n for n in nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if principled is None:
        nodes.clear()
        principled = nodes.new('ShaderNodeBsdfPrincipled')
        output = nodes.new('ShaderNodeOutputMaterial')
        mat.node_tree.links.new(principled.outputs.get('BSDF'), output.inputs.get('Surface'))
    _set_socket(principled, ('Base Color',), base_color)
    _set_socket(principled, ('Metallic',), float(metallic))
    _set_socket(principled, ('Roughness',), float(roughness))
    _set_socket(principled, ('IOR',), float(ior))
    _set_socket(principled, ('Coat Weight', 'Clearcoat'), float(coat))
    if emission_color is not None:
        _set_socket(principled, ('Emission Color', 'Emission'), emission_color)
        _set_socket(principled, ('Emission Strength',), float(emission_strength))
    return mat


def assign_material(obj, material):
    if obj.type != 'MESH':
        return obj
    if len(obj.data.materials):
        obj.data.materials[0] = material
    else:
        obj.data.materials.append(material)
    return obj


def add_tapered_tube(
    name: str,
    points,
    radii,
    sides=10,
    material=None,
    collection=None,
    cap_ends=True,
):
    """Create a tapered tube along a 3D polyline; useful for branches, horns and limbs.

    `points` is a sequence of XYZ coordinates; `radii` is one radius per point.
    A parallel-transport-style frame reduces sudden twisting along curved paths.
    """
    pts = [Vector(p) for p in points]
    rs = [float(r) for r in radii]
    if len(pts) < 2 or len(pts) != len(rs):
        raise ValueError('points and radii must have the same length >= 2')
    if sides < 3:
        raise ValueError('sides must be >= 3')
    if any(r <= 0 for r in rs):
        raise ValueError('all radii must be positive')

    tangents = []
    for i in range(len(pts)):
        if i == 0:
            tangent = pts[1] - pts[0]
        elif i == len(pts) - 1:
            tangent = pts[-1] - pts[-2]
        else:
            tangent = pts[i + 1] - pts[i - 1]
        if tangent.length < 1e-8:
            raise ValueError('consecutive points produce a zero-length tangent')
        tangents.append(tangent.normalized())

    vertices = []
    previous_right = None
    for center, tangent, radius in zip(pts, tangents, rs):
        if previous_right is None:
            reference = Vector((0, 0, 1)) if abs(tangent.z) < 0.9 else Vector((1, 0, 0))
            right = tangent.cross(reference).normalized()
        else:
            right = previous_right - tangent * previous_right.dot(tangent)
            if right.length < 1e-7:
                reference = Vector((0, 0, 1)) if abs(tangent.z) < 0.9 else Vector((1, 0, 0))
                right = tangent.cross(reference)
            right.normalize()
        up = tangent.cross(right).normalized()
        previous_right = right.copy()
        for j in range(sides):
            angle = 2.0 * math.pi * j / sides
            offset = radius * (math.cos(angle) * right + math.sin(angle) * up)
            vertices.append(tuple(center + offset))

    faces = []
    ring_count = len(pts)
    for ring in range(ring_count - 1):
        a = ring * sides
        b = (ring + 1) * sides
        for j in range(sides):
            jn = (j + 1) % sides
            faces.append((a + j, a + jn, b + jn, b + j))
    if cap_ends:
        faces.append(tuple(reversed(range(sides))))
        last = (ring_count - 1) * sides
        faces.append(tuple(last + j for j in range(sides)))

    mesh = bpy.data.meshes.new(name + '_Mesh')
    mesh.from_pydata(vertices, [], faces)
    mesh.validate(verbose=False)
    mesh.update()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    link_object(obj, collection)
    if material is not None:
        assign_material(obj, material)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    return obj


def add_curve_tube(name: str, points, radius=0.05, material=None, collection=None, resolution=12):
    """Create a beveled poly curve, useful for cables, roots and decorative lines."""
    curve = bpy.data.curves.new(name + '_Curve', type='CURVE')
    curve.dimensions = '3D'
    curve.resolution_u = max(1, int(resolution))
    curve.bevel_depth = float(radius)
    curve.bevel_resolution = 3
    curve.resolution_u = max(1, int(resolution))
    spline = curve.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for p, co in zip(spline.points, points):
        p.co = (float(co[0]), float(co[1]), float(co[2]), 1.0)
    curve.use_fill_caps = True
    obj = bpy.data.objects.new(name, curve)
    link_object(obj, collection)
    if material is not None:
        obj.data.materials.append(material)
    return obj


def add_uv_sphere(name, location, scale=(1, 1, 1), material=None, collection=None, segments=24, rings=16):
    """Create a UV sphere and move it to a chosen collection."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    if collection is not None:
        for current in list(obj.users_collection):
            current.objects.unlink(obj)
        collection.objects.link(obj)
    if material is not None:
        assign_material(obj, material)
    return obj


def add_ico_sphere(name, location, radius=1.0, subdivisions=2, material=None, collection=None):
    """Create a low-poly ico sphere, useful for rocks and stylized foliage clusters."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, radius=radius, location=location)
    obj = bpy.context.object
    obj.name = name
    if collection is not None:
        for current in list(obj.users_collection):
            current.objects.unlink(obj)
        collection.objects.link(obj)
    if material is not None:
        assign_material(obj, material)
    return obj
