# Hard-Surface Modeling and Complex Mechanical Details

## Shape construction

- Decompose the object into primary shell, secondary panels, functional parts, fasteners, and surface markings.
- Use exact dimensions and a documented unit scale. Build from reference measurements or a dimension table.
- Use a clean base mesh/profile for the main silhouette. Use separate parts where seams or material breaks are intentional.
- Use Mirror for symmetry, Array for repeated elements, curves for pipes/cables, and lathe/Screw for rotational parts.

## Boolean workflow

1. Apply object scale or otherwise ensure the cutter and target have predictable transforms.
2. Ensure the cutter penetrates the target fully; avoid coplanar faces and tangential contact.
3. Use an appropriate Boolean solver available in the current Blender version; inspect the modifier's RNA rather than assuming properties.
4. Keep the cutter and modifier editable until the result passes inspection.
5. Inspect the hole from front, back, and grazing-light angles. Check for internal faces, shading artifacts, and non-manifold edges.
6. Add bevels after major cuts where appropriate. Keep bevel width smaller than nearby feature spacing and avoid self-intersection.
7. Recalculate normals and inspect weighted/auto-smooth behavior using the current version's supported workflow.

Use manually modeled loops instead of booleans when the surface must deform, subdivide cleanly, or carry a specific edge flow.

## Small details

Choose the representation based on distance and function:

- Real geometry: silhouette-changing bolts, deep holes, large seams, protrusions, functional slots.
- Decals: labels, logos, panel lines, warning marks, painted numbers.
- Normal/height maps: tiny grooves, screws, stamped marks, scratches, pores.
- Geometry Nodes/instances: repeated screws, vents, ribs, rivets, louvers.

Do not add microgeometry that becomes sub-pixel at the target camera distance. Check the smallest projected feature in the game view.

## Topology and shading

- Keep bevel widths consistent and controlled.
- Use support loops or bevel modifiers to control edge highlights; do not over-subdivide flat panels.
- Use weighted normals/normal smoothing where appropriate and supported.
- Keep separate material regions deliberate and simple.
- Avoid long thin triangles, self-intersections, zero-area faces, and accidental internal geometry.
- Apply/convert modifiers only on an export copy or after a verified milestone.

## SVG and profile-based geometry

For clean logos, icons, emblems, and silhouette parts, import SVG as curves, set extrusion and bevel depth, inspect holes/contours, assign materials, and convert to mesh only when needed for export or downstream operations. Check that the imported curve has correct fill and no missing inner contours.

## Important distinction

Hard-surface modeling is about precise shape, clean silhouette, controlled bevels, and readable highlights—not maximum polygon count. Use a CAD tool when the task requires strict parametric engineering constraints beyond Blender's polygon workflow.
