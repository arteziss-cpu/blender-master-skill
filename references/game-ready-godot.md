# Game-Ready Assets and Godot GLB Pipeline

## Asset structure

Keep the editable source separate from export-ready geometry. Recommended collections:

- `ASSET_<name>/GEO` — render meshes.
- `ASSET_<name>/RIG` — armature and rig controls (exclude controls if not exported).
- `ASSET_<name>/COLLISION` — simplified collision meshes.
- `ASSET_<name>/LOD` — LOD variants.
- `ASSET_<name>/PRESENTATION` — camera, floor, lights, render-only objects.
- `ASSET_<name>/SOURCE` — cutters, guides, references, high-poly sources.

Use stable names and origins. Document the intended forward axis, up axis, scale, and pivot. Blender is Z-up; verify the glTF exporter and Godot import settings rather than assuming orientation.

## Geometry optimization

- Establish triangle and texture budgets from target platform, camera distance, asset importance, and expected number of instances.
- Hero characters may justify more geometry than background foliage. Do not apply one budget to every asset class.
- Use LOD0/LOD1/LOD2 only where they produce a meaningful performance benefit. Preserve silhouette and face readability in lower LODs.
- Use instances for repeated props and foliage where possible.
- Bake high-poly sculpt detail into normal/AO maps for lower-poly game meshes.
- Keep collision geometry simple and separate; do not use the render mesh as a complex physics collider without a reason.
- Remove hidden/internal geometry and unused materials, but preserve intentional intersections that are part of the stylized design.

## GLB material compatibility

- Use a glTF-compatible Principled BSDF subset.
- Bake unsupported procedural nodes, complex layered shaders, and render-only effects to texture maps.
- Check alpha mode, double-sided foliage, transmission, emissive behavior, and normal-map tangent space in the target engine.
- Avoid assuming that Cycles-only effects or Blender compositor effects will transfer to Godot.

## Export procedure

1. Save the source `.blend`.
2. Run technical QA on the export collection.
3. Create a clean export selection containing only intended asset objects.
4. Exclude studio lights, cameras, floors, reference images, cutters, and hidden construction objects unless explicitly required.
5. Export binary glTF (`.glb`) with materials, UVs, normals, and animations only when needed.
6. Re-import the GLB into a clean Blender file or inspect it with a glTF viewer.
7. Import into Godot and check scale, orientation, pivots, hierarchy, materials, alpha, animation, and collision.
8. Inspect at gameplay camera distance and under gameplay lighting.

## Godot-specific checks

- Confirm the model's forward/up orientation against the Godot scene convention.
- Check that material roughness/metallic values look similar under Godot's renderer and environment.
- Check transparent foliage for sorting and shadow artifacts.
- Check armature names, bone hierarchy, skinning, animation clips, and root motion if present.
- Configure collision and navigation separately from visual meshes.
- Record import settings and any engine-side overrides in the asset README.

## Deliverable manifest

For each asset, record: source file, GLB file, dimensions, triangle count, materials, texture maps/resolutions, LODs, collision meshes, rig/animation state, and target Godot version/import notes.
