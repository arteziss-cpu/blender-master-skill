# Construct geometry from calibrated contours

Use this route for reference-critical components with visible front and side envelopes.
`scripts/contour_reconstruction.py` constructs geometry; `reference_compare.py` only measures images.

## Calibration and construction
1. Archive the source image/hash and exact crop bounds. Mark crown/floor and common landmarks.
2. Record pixels per model unit, image origin, horizontal direction and camera projection.
   `pixel_outline(points, origin, pixels_per_unit)` flips image Y into world Z.
   A single image does not determine hidden depth. Generated turntables may contradict each other;
   label approximate calibration and inferred boundaries explicitly.
3. Split limbs, holes, sheets and overlapping parts into components. Trace simple front X/Z
   and side Y/Z polygons in the SAME world height range. Do not join separated legs or arms.
4. `loft_profiles(front, side, levels=16, segments=32, exponent=2)` samples shared heights
   including outline vertices, and constructs connected superellipse sections with closed caps.
   Exponent 2 is elliptical; 4�6 is boxier. Supported exponent range is 0.5�16.
   Both widths and depth vary with the traces; no primitive bounding-box substitution.
5. Reject unsupported input instead of quietly changing the reference: self intersections,
   multiple scanline intervals, horizontal interior ledges, point endpoints, mismatched heights.
   Split stepped shapes into parts. Pointed crowns, face cavities, cape cloth and sculpted anatomy
   need dedicated topology; a solid envelope is not a universal constructor.
6. `solve_landmark(observations)` fits a 3D point from orthographic observations with
   orthonormal `u`, `v`, pixel-to-world `xy`, optional camera `origin`, positive `weight`.
   It returns residuals; one view raises underdetermined depth. Perspective cameras require
   camera estimation/reprojection instead of treating the image as orthographic.
7. `build_from_contours.build_spec(spec, collection)` preflights all parts before adding meshes,
   recalculates outward normals and creates cylindrical side UVs plus planar cap UVs.
   Spec fields: `parts` list, each with unique `name`, `front`, `side`, optional `levels`,
   `segments`, `exponent`, linear RGBA `color`; optional `projection_status`.
   No code strings or external services are executed.

CLI (start in an empty Blender process; output directory must be new):
```
blender -b --factory-startup --python scripts/build_from_contours.py -- --spec asset.json --output new_output
```
It saves construction evidence, technical QA and editable `.blend`; GLB is exported only
when QA has no errors. Studio objects are outside the asset collection.

## Required visual loop
Render a plain shape pass before details. Match camera and global registration using source
landmarks; retain overlays from front/side/back. Repair geometry, not the overlay image.
Do not hide proportion errors behind emissive trim, painted lighting or per-part image warps.
Preserve openings and separate cloth sheets. Mount details on the revised support surface.
Then verify base colors, roughness, coat, lighting and glTF material roundtrip separately.
At least two inspected repair passes remain required. Technical QA and contour agreement do
not certify artistic acceptance, hidden-surface truth, rigging or Godot import.

Validated implementation example: Cyber Shadow 007 uses manually traced leg envelopes,
source-guided hood envelope deformation preserving its opening, and independent source/GLB checks.
Its illustrated source is not confirmed orthographic; no exact-match promise follows from it.

## Volume gate for a single illustrated view
A high silhouette overlap from one camera can conceal a flattened creature. Before surface detail, record cross-section width/depth at skull, muzzle, neck and torso, and their anatomical axes. When side evidence is absent, choose explicit plausible depth hypotheses rather than a small uniform extrusion; label them inferred. Render neutral clay from the source camera, an orthogonal depth view, top and an oblique view. Inspect jaw width, paired eye/limb placement, chest wrap and wing roots in these views. A source-camera match does not pass this volume gate by itself. Do not increase depth globally: each anatomical mass and attachment needs its own section and connected volume.

When repeated local stretching preserves a rejected face, save the checkpoint and rebuild that component from separately controlled skull, muzzle/bridge, jaw, cheek and brow masses. Unite/interlock them with intentional planes and transitions; then place sockets, nostrils, horns and mouth on the revised 3D support. Replace chest plates as curved overlapping forms around the torso, not a front-facing stripe. Compare the rebuilt component to the source and inspect its orthogonal/oblique volume before reattaching details. Preserve approved palette and unrelated parts. User appearance acceptance remains separate from both volume checks and export QA.
