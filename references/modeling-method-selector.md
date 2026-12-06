# Modeling Method Selector

Choose the method by geometry behavior, not by habit.

| Feature / asset | Primary method | Supporting methods | Avoid |
|---|---|---|---|
| Stylized body/head/limbs | Sculpt/blockout, custom meshes, metaballs or overlapping volumes | Voxel remesh, subdivision, retopology, curves | A pile of visibly disconnected primitives for a hero character |
| Face and expression | Dedicated facial meshes and carefully placed landmarks | Shape keys, sculpt, normal/decal details | Tiny spheres as a substitute for every facial contour |
| Horns, tails, roots, cables | Tapered curve/tube or swept profile | Custom ring mesh, bevel curve | Long chains of overlapping cylinders |
| Tree trunk and branches | Tapered branching tubes with controlled junction overlap | Curves, Geometry Nodes, mesh conversion | Uniform cylinders with no taper or hierarchy |
| Leaves/grass | Instanced cards or low-poly leaf meshes | Geometry Nodes, alpha textures, vertex colors | Thousands of unique high-poly leaves |
| Rocks | Icosphere/custom base mesh + controlled deformation | Sculpt, displacement, weighted random scatter | Purely smooth UV spheres with a rock material |
| Mechanical shell | Profile extrusion or carefully controlled polygon mesh | Bevel, weighted normals, mirror | Applying subdivision indiscriminately |
| Holes/slots/cavities | Boolean Difference with a well-overlapping cutter | Retopology or manually built loops for deformation-critical areas | Coplanar cutters or non-applied object scale |
| Repeated holes/bolts/panels | One master detail + Array/Geometry Nodes/instances | Mirror, linked duplicates | Hand-placing every copy independently |
| Circular/turned parts | Lathe/Screw or profile revolution | Solidify, bevel | Boolean stacks for a simple rotational profile |
| Pipes/handles/rims | Curve with bevel profile or swept mesh | Solidify, caps | Many short cylinders joined by eye |
| Raised logo/emblem | SVG curve import, extrusion and bevel | Convert to mesh for export, UV/material assignment | Rebuilding a clean vector contour vertex by vertex |
| Fine surface texture | Normal/roughness/AO maps, decals, procedural shader | Geometry for close-up silhouette features | Modeling every scratch, pore, or printed marking |

## Decision sequence

1. Does the feature change the silhouette at gameplay distance? If yes, use geometry.
2. Does it create a real opening, cavity, or cast shadow? If yes, consider Boolean or modeled topology.
3. Is it repeated many times? Use Array, Geometry Nodes, or linked instances.
4. Is it organic and smoothly varying? Use sculpting, swept tubes, or procedural deformation.
5. Is it a hard, dimensioned edge? Use profile modeling, controlled bevels, and normal management.
6. Is it only a surface mark? Use decal, texture, or normal map.
7. Does it deform in animation? Plan edge flow, deformation zones, and retopology before final detail.

## Universal construction pattern

- Blockout → primary forms → secondary forms → tertiary details → materials → lighting → QA → optimization → export.
- Keep the blockout and source geometry available until final validation.
- Use a component/connection map for assemblies. For example: `branch_root intersects trunk`, `leaf_cluster attaches to twig`, `eye sits on face shell`.
- Prefer measurable offsets and explicit dimensions to guessed coordinates.
- Keep a deterministic random seed for procedural variation so rebuilds remain reproducible.

## Extended families
Use specialization-atlas.md for architecture, vehicles, products, clothing, grooming and effects.
Use procedural-and-detail.md for instance domains, detail budgets and baking; advanced-organic-and-nature.md when coherent shape needs more than primitives.
