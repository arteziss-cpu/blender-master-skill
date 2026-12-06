# Geometry Nodes, assemblies and micro detail
Read for repetition, procedural assets, engraving, scales, panels, terrain scatter or large scenes.

## Parameter contract
Keep authored parameters, seed, unit scale, input/output object contracts and Blender version with the asset. Build a small explicit graph and inspect available node/socket identifiers on the running Blender; do not paste 5.3-only SDF/zone examples into 4.5.
Use attributes on the correct point/edge/face/instance domain; test a single element before instancing. Clamp spacing, taper, bend radius and feature size to valid ranges. Retain the editable node group and prototype.
Preview one instance, then a small population, then production density. Instances reduce authoring cost; realize only as required by export and measure evaluated output, not just source counts.

## Distribution
Use measured guide curves, surface tangent frames, slope/height masks and exclusion volumes. Sample density and orientation to match the reference, including intentional empty regions. Randomness varies a correct master, not a substitute for the correct shape.
Validate intersections, projection side and normal direction; avoid scale placement inside adjacent limbs or roof tiles crossing ridges. Record seed changes as design changes because they invalidate pixel comparisons.

## Detail decision
- Silhouette, deep recess, opening, strong parallax or casting edge at target distance: geometry/profile/boolean.
- Small shallow relief: normal/displacement map if runtime supports it.
- Printed marks and color boundaries: exact authored texture/decal; separate roughness when required.
- Repeated structural elements: instances/Array with measured spacing.
Use the target pixel footprint and camera distance to select detail level; a tiny groove should not multiply the entire asset budget.
Keep decal offset/thickness small and inspect grazing angles for floating and z-fighting. Engrave actual cavities when the reference requires them; a black line is not proof of a cut.

## Bake and UV route
Preserve high and low source separately. Prepare UVs, consistent texel density and sufficient island padding for mipmaps. Explicitly choose tangent-space normal convention and triangulation strategy.
Test cage/ray distance on a small difficult patch; inspect bleed from neighboring parts. Bake color separately from lighting, use non-color data for normal/roughness/metallic/AO, and test map round-trip on the low mesh before full export.
Tileable and trim-sheet workflows fit repeated surfaces; UDIM/source shader complexity may require consolidation for the target game format.
