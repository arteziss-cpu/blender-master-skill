"""Deterministic stylized tree example. Run inside Blender.

  blender -b --python procedural_tree.py
"""
from __future__ import annotations

import math
import random
import bpy
from mathutils import Vector
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / 'scripts'))
from asset_helpers import get_collection, make_principled_material, add_tapered_tube, add_ico_sphere


def build_tree(seed=17, height=5.0, crown_radius=2.2):
    random.seed(seed)
    collection = get_collection('ASSET_StylizedTree')
    bark = make_principled_material('MAT_Tree_Bark', (0.19, 0.075, 0.035, 1), roughness=0.82)
    leaf_a = make_principled_material('MAT_Leaf_Green', (0.12, 0.34, 0.075, 1), roughness=0.72)
    leaf_b = make_principled_material('MAT_Leaf_Light', (0.28, 0.48, 0.09, 1), roughness=0.78)

    trunk_points = [(0, 0, 0), (0.03, 0.0, height * 0.28), (-0.08, 0.02, height * 0.58), (0.04, 0.03, height)]
    trunk_radii = [0.34, 0.27, 0.17, 0.07]
    add_tapered_tube('GEO_Trunk', trunk_points, trunk_radii, sides=12, material=bark, collection=collection)

    branch_roots = [0.42, 0.57, 0.70, 0.80]
    for index, t in enumerate(branch_roots):
        z = height * t
        angle = index * (2 * math.pi / len(branch_roots)) + random.uniform(-0.25, 0.25)
        length = crown_radius * random.uniform(0.65, 1.0)
        dx, dy = math.cos(angle), math.sin(angle)
        end = (dx * length, dy * length, z + random.uniform(0.45, 1.0))
        mid = (dx * length * 0.52, dy * length * 0.52, z + 0.35)
        add_tapered_tube(
            'GEO_Branch_{:02d}'.format(index + 1),
            [(0, 0, z), mid, end],
            [0.13 * (1 - t * 0.35), 0.085, 0.025],
            sides=8,
            material=bark,
            collection=collection,
        )

    # A few deliberately varied low-poly foliage clusters, not individual leaves.
    for index in range(34):
        z = random.uniform(height * 0.48, height * 1.05)
        radial = crown_radius * math.sqrt(random.random())
        angle = random.uniform(0, 2 * math.pi)
        x, y = math.cos(angle) * radial, math.sin(angle) * radial
        size = random.uniform(0.28, 0.58)
        cluster = add_ico_sphere(
            'GEO_LeafCluster_{:02d}'.format(index + 1),
            (x, y, z),
            radius=1.0,
            subdivisions=1 if size < 0.42 else 2,
            material=leaf_a if index % 3 else leaf_b,
            collection=collection,
        )
        cluster.scale = (size * random.uniform(0.85, 1.2), size, size * random.uniform(0.8, 1.25))
        cluster.rotation_euler[2] = random.uniform(0, 2 * math.pi)

    return collection


if __name__ == '__main__':
    build_tree()
    print('Created ASSET_StylizedTree')
