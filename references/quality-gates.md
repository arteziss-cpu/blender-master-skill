# Quality Gates and Acceptance Checklist

A model passes only when all required technical gates and the visual review appropriate to its asset class are complete.

## Technical gates

| Check | Pass condition | Typical repair |
|---|---|---|
| Geometry exists | Mesh has vertices and faces | Rebuild failed component |
| Coordinates | No NaN/Inf values | Find invalid procedural inputs |
| Dimensions | World-space bounds match brief within stated tolerance | Fix scale/origin/coordinates |
| Zero-area faces | None above chosen epsilon | Remove degenerate faces and rebuild |
| Loose vertices | None unless intentionally documented | Clean mesh |
| Manifoldness | Closed solids pass; open cards/surfaces are explicitly exempted | Close holes or classify surface correctly |
| Connected components | Matches intended separate-part count | Fix floating parts or update expected design |
| Normals | Consistent orientation and no obvious shading artifacts | Recalculate normals, inspect modifiers |
| Materials | All render meshes have intended material slots | Assign/repair materials |
| UVs | Required UV layer exists and has valid coverage | Unwrap or bake |
| Triangle budget | At or below asset-specific budget | Decimate, retopo, instance, or bake detail |
| Transforms | Export transforms and origins are intentional | Apply rotation/scale on export copy if needed |
| Textures | Paths resolve and maps use correct color spaces | Pack/relink/bake maps |
| Export | GLB exists, non-empty, and re-imports | Fix exporter/context/material compatibility |

## Visual gates

### All assets

- Primary silhouette reads at actual gameplay distance.
- Proportions and key landmarks match the brief/reference.
- No accidental floating geometry, visible gaps, z-fighting, or intersections.
- Materials read correctly under neutral and target lighting.
- Highlights do not erase form; shadows clarify contact and depth.
- Fine detail is not below useful pixel size or converted into visual noise.

### Characters and creatures

- Front, side, three-quarter, back, and face close-up reviewed.
- Eye alignment, expression, mouth, muzzle, horns, ears, hands, feet, and joints checked.
- Attachment points do not show gaps when viewed close.
- Deformation tested in representative extreme poses if rigged.

### Trees and foliage

- Crown and trunk silhouette are distinct from other variants.
- Branch roots do not visibly detach.
- Leaf density and scale read at gameplay distance.
- Alpha sorting/shadows checked in Godot if cards are used.
- LOD transition does not cause obvious popping or silhouette collapse.

### Hard-surface props

- Holes are genuinely open where required.
- Bevel widths are consistent and do not self-intersect.
- Panel seams, screws, and vents have logical spacing and scale.
- No boolean artifacts or shading pinches under grazing light.

## Visual iteration protocol

1. Render four or more useful angles and at least one macro view for detailed assets.
2. Compare with reference/brief and write the three highest-impact defects.
3. Repair one category at a time.
4. Render again and verify the repair did not damage another view.
5. Repeat for at least two rounds on complex or reference-driven work.
6. If uncertainty remains, report it honestly and keep the asset in review status rather than labeling it finished.

## Severity

- **Blocker:** missing geometry, wrong silhouette, broken export, missing required textures, failed rig, severe non-manifold geometry for a closed asset.
- **Major:** visible gaps, wrong proportions, broken material response, serious shading artifacts, failed LOD/collision expectations.
- **Minor:** small surface irregularity, slight texture mismatch, low-impact decorative inconsistency.

Do not export as final while a blocker remains. Major defects require repair or explicit user acceptance.
