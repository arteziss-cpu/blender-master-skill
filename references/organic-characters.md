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
