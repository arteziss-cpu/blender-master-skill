# Organic Characters and Creatures

## Design before geometry

Create a proportion sheet before building:

- Total height and width, head/body ratio, shoulder/hip width, limb lengths, tail/horn/ear extents.
- Silhouette landmarks: crown, brow, muzzle, jaw, shoulders, elbows, knees, feet, tail tip, wings, horns.
- Face landmarks: eye centers, eye shape, pupil direction, muzzle/nose, mouth curve, cheek volume, brow ridge.
- Style tokens: head-to-body ratio, eye size, edge softness, color blocking, gloss level, surface texture scale.

For a game mascot or chibi creature, keep the silhouette readable at the smallest expected screen size. Do not spend geometry on details that disappear in gameplay.

## Recommended build order

1. Create a neutral clay blockout with head, torso, pelvis, limbs, and tail/appendages.
2. Check front, side, and three-quarter silhouettes. Fix proportions before facial details.
3. Choose one of two workflows:
   - **Modular stylized workflow:** separate mesh parts with controlled overlaps, smooth shading, bevels, and deliberate material boundaries. Good for cute/stylized game characters and code-driven generation.
   - **Unified organic workflow:** sculpt/voxel-remesh a unified mass, then retopologize and UV unwrap. Better for complex anatomy and deformation, but requires stronger sculpting/retopo capability.
4. Build facial features as designed forms. Check eye shape, spacing, pupil direction, muzzle depth, mouth thickness, and expression at close range.
5. Add horns, claws, spikes, ears, whiskers, fur clumps, scales, armor, or accessories with curves, swept meshes, instancing, or separate components.
6. If rigging is required, define the skeleton and deformation zones before final topology. Test extreme poses before finalizing.
7. Add secondary surface detail using normal maps, sculpted detail, or geometry according to camera distance.

## Geometry rules

- Use smooth shading on curved organic surfaces; preserve deliberate hard edges at armor, claws, teeth, and material transitions.
- Avoid obvious intersections at visible joints. Hide necessary overlaps inside the body and inspect them in macro renders.
- Use consistent thickness for ears, fins, membranes, wings, and clothing.
- For tapered appendages, use swept/tapered tubes rather than stacks of cylinders.
- Keep eyes as separate readable components where appropriate; give them a dedicated material and controlled catchlights.
- Avoid tiny decorative details that collapse into blobs after export or mipmapping.

## Face QA

Render a close-up and inspect:

- eye shape and size match the design;
- eye centers are aligned to the intended face plane;
- pupils point in a coherent direction;
- mouth is a continuous intentional curve, not accidental dotted geometry;
- nose/muzzle volume reads from front and side;
- eyebrows/eyelids do not intersect unexpectedly;
- no floating pieces or visible gaps at the head/body junction.

## Game-ready notes

- Separate hero geometry from tiny surface detail.
- Use a deformation-friendly retopology for characters that bend.
- Keep material slots controlled; combine texture atlases where draw-call pressure matters.
- Use LODs that preserve face readability and silhouette.
- If a high-quality sculpt is imported, bake normal/AO maps to the game mesh and inspect the bake under grazing light.

## Bilateral parts: construction and verification

When the reference specifies a symmetric character or paired appendages, declare the sagittal plane, mirrored part pairs and intentional asymmetries before construction. Do not infer that a far wing is absent because it is occluded in one picture.

- For native construction, author one well-formed half of each symmetric feature and use a Mirror modifier or a shared mirrored source for the other side. Set an explicit mirror plane/object and inspect transforms. Use bisect/clipping/merge only where a continuous center seam is intended; separate wings do not need to be welded across the torso. Preserve the editable half and modifier in the source, applying on an export copy.
- For a generated mesh with a defective or missing partner, preserve the raw base, isolate the corresponding feature, and rebuild or mirror the better side through the declared plane. Do not globally mirror an approved asymmetric tail, pose, costume detail or markings. If the design's symmetry is uncertain, record that uncertainty instead of silently imposing it.
- Verify every declared pair independently: two identifiable attached appendages (which may belong to one continuous mesh), corresponding root/tip/joint landmarks, comparable span/area/thickness and visible membrane on both wings. Compare reflected world-space geometry or sampled surface points with a tolerance declared from reference/part scale before measurement; do not enlarge it to hide an observed defect. A successful Mirror operation alone does not prove correct anatomy or attachment.
- Inspect front and back orthographic views with both sides unobscured, then side/top and an oblique view for thickness and attachment. A three-quarter view can be useful but must be labeled as a model render, not supplied reference art. Distinguish camera occlusion from genuinely missing geometry using the scene and opposite views.
- A missing partner, zero-thickness substitute, detached root or failed required symmetry check blocks final delivery as a completed character, even if generic mesh QA/export passes. Keep a reviewable prototype label until repaired; repeat the pair checks after GLB reimport. Approved pose/asymmetry takes precedence over a neutral symmetric template. User-specific preview/publication holds include automatic Skill apply/push side effects; do not invoke an auto-publishing update while that hold is active.
