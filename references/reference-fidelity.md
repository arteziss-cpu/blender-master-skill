# Reference reconstruction: geometry, appearance and evidence
Read for supplied references or a rejected resemblance. Use original images and explicit user corrections as the target; an earlier failed model is not a new brief.

## Contract before construction
Save reference_contract.json beside the asset, with source paths/SHA256, view roles, known scale, pose/camera assumptions, component counts, normalized landmarks, contour widths at several heights, palette regions, markings and asset-specific absent parts. Record uncertainty: a single picture does not uniquely determine back geometry, roughness and illumination.
Keep the user's requested accuracy; do not silently substitute a new design. For original design, write the intended visual contract and mark invented choices instead.

Treat reconstruction as inverse rendering: separate shape, materials, lighting and camera. A dark region may be cast shadow, cavity, pigment or reflection; compare across views before choosing geometry. A bright stripe may be a softbox reflection, not a white texture stripe. Classify uncertain evidence and test one explanation at a time.

## Part-level appearance inventory

Use when a reference has layered colored details, or the user accepts the main masses but rejects finishing. Before painting or remapping, extend the asset's reference contract with an appearance inventory. Each reference-critical feature has:

| Field | Evidence to retain |
|---|---|
| Part and source | Component/subregion ID, original view and crop; implementation object, face set or mask |
| Footprint | Boundary anchors, width/height or area relative to its parent part, and placement |
| Color and layers | Color per subregion and the ordered inner/outer regions of nested details |
| Visibility | Which surface is in front, behind or partly hidden in front, side and oblique views |
| Response and status | Surface/emitter role, expected visible response, comparison image and verified/missing/uncertain status |

Fill this from the original views before treating a shared palette as a match. A blue shoulder cap and a white sleeve, or a dark cuff with a thin blue trim, need separate boundaries even when one generated mesh contains both. Define region masks from actual components/topology or measured local part frames; validate any world-coordinate thresholds on the posed model. Projected screen graphics must stay on the screen surface and must not recolor foreground hair.

Check frames, neck gaps, belts versus garment hems, pocket trims, straps and inset markings as distinct features. For eyes and symbols, compare footprint relative to the screen/panel; a colloquial “several times larger” is a cue to measure, not an unverified linear scale factor. For nested accents, compare each ring, disk, insert and housing rather than one average color.

Review presence, footprint, boundaries, occlusion and response for every requested feature in source/model close-ups. Prioritize a few repairs per pass while retaining the complete inventory; unresolved or uncertain features remain listed at delivery. Preserve accepted masses and pose while correcting these local regions. Inventory coverage does not establish numerical likeness or user acceptance.

## Register comparable views
Match pose, projection, framing and scale before image metrics. One global camera/similarity registration is allowed; independently warping limbs conceals defects. Use orthographic projection only when the source supports it. Preserve the registration parameters and camera metadata.
Generate:
- binary silhouette masks for contour;
- clay views for volume, attachment and normals;
- neutral material views for palette and surface response;
- matched beauty views for the overall appearance, plus close-ups of identity features.
Original reference remains authoritative; keep a preferred earlier result only to detect regression.

## Executable silhouette measurement
Run inside Blender:
`blender -b --factory-startup --python-exit-code 1 --python scripts/reference_compare.py -- --reference-mask ref_mask.png --render-mask model_mask.png --foreground dark --registration registration.json --min-iou <asset-specific-threshold> --output silhouette_report.json`
Masks must be opaque black/white or explicit alpha masks, same dimensions. Prepare/inspect the reference mask; do not feed a color photograph and pretend thresholding isolates the subject. Pixel rows in diagnostics follow Blender's bottom-up image buffer.
registration.json fields: confirmed (boolean), reference_view, render_view (same view), notes (how camera/pose were matched), reference_sha256 and render_sha256 (actual file hashes).
The tool records IoU, area, bounding boxes, centroids and per-row occupied pixel counts. Missing or stale registration or omitted threshold returns UNVERIFIED. It does not align images, extract masks, judge symbols, validate hidden geometry or prove complete artistic fidelity. Specify tolerances per asset/view; never invent measured percentages. Output files are created exclusively, preserving old evidence.

## Acceptance and repair
Keep separate technical_status, silhouette_status, appearance_status and user_acceptance. A technical PASS cannot override a visual FAIL or user rejection. IoU alone misses internal facial/marking defects.
For each high-impact defect save view, region, expected/observed property, severity and next test in visual_fidelity_report.json. Wrong primary contour blocks detailing; a WIP diagnostic save is still allowed.
Repair one class (shape, material, light or camera), render identical views and compare accepted features. When repeated local parameter changes do not recover the contour, change construction method. Update the brief if the user changes the target.
Store contract, camera settings, masks, comparisons, material audit and review with the run via feedback attachments; generated files are not automatically user-approved.

## Detail obligations before blockout

Before building a reference-driven asset, inspect all supplied detail crops and add a compact obligation ledger for design-critical and explicitly requested details. Do this before blockout so a correct silhouette cannot make forgotten finishing invisible. Build details after the main forms are stable; planning them early does not mean decorating a wrong shape.

For each obligation retain: original view/crop, target part and coverage, feature scale/count/density/direction, relief versus pigment/emission role, chosen implementation (shaped geometry, decal or baked normal/roughness/color), export representation, and actual close-up/reimport evidence. Use statuses planned, implemented-unverified, verified, missing or uncertain. A shared red material does not fulfill a scale obligation; generic noise does not fulfill coherent scales, wood grain or branching fractures.

For scales, check stagger/overlap, tangent orientation, density changes at face/joints, attachment and protrusion under grazing light. For wood inspect grain direction, seams and knots; for crystal inspect true facet shape and fracture/emitter footprint. Choose geometry for silhouette/parallax and baked maps for fine relief, keeping their distinct claims explicit.

After remesh, smoothing, decimation, material replacement or atlas baking, re-check the ledger: those operations can erase relief or markings while leaving silhouette unchanged. Inspect matched beauty and close-up grazing-light views, and the reimported GLB with the maps/material channels actually used there. A file/node or a rendered preview alone is not evidence that the requested feature survived export.

A missing design-critical or explicitly requested detail blocks a completed-reference-match claim. Delivering an explicitly labeled prototype for user review is allowed, with the omitted features named; do not silently reduce the agreed scope or substitute a resemblance percentage. Preview/publication holds continue to apply.
