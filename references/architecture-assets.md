# Reference-driven architecture and hard-surface assemblies
Read for houses, interiors, ruins, bridges and modular built assets; combine with hard-surface.md.

## Measure structure before ornament
Record total dimensions, storey heights, roof pitch, eaves, opening centers/ratios, wall thickness and camera perspective from the source. Use known door/character dimensions only as documented scale assumptions. Establish facade silhouette and roof intersection before bricks or trim.
Build arches from their measured profile, including depth and reveals; make actual openings when they affect sightlines/shadows. Preserve editable boolean cutters or deliberate edge loops. A dark rectangle is not a window cavity.
For complex roofs use intersecting plane/section studies and ridge/eave guides, not arbitrary overlapping boxes. Inspect corners and drainage joins from above and below.

## Repetition and modules
Define grid size, origin, wall-thickness and snapping contract. Use master roof tiles/bricks/ornaments with Array/Geometry Nodes/linked instances; constrain rows to the observed pattern. Seed small variation and keep landmarks/structural alignment fixed.
Check door clearance, stair rise/run, module seams, collision and human scale. Do not realize every instance before the target exporter requires it; measure the evaluated export budget.

## Materials and grounding
Separate structural geometry from surface relief. Use trim sheets and tileable maps for repeatable detail; geometry for silhouette, deep joints and opening shadows. Keep texel density coherent.
Build wetness, moss, soot or edge wear as controlled masks responding to location and reference, not uniform noise. Distinguish mortar cavities, actual stone edges and normal-map detail. Read surface-reconstruction.md for wet stone/reflections.
Validate contact with terrain, roof-wall joins, light leakage and openings in clay and lit views; isolated beauty angles hide these defects.

## Deliver
Editable source and construction settings, module dimensions/pivots, UV/material set, collision/runtime copy, reference-matched facade/side/roof views and QA. Hidden interior geometry is inferred unless sourced; label it rather than claim exact reconstruction.
