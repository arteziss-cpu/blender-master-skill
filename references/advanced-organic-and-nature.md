# Complex organic surfaces, plants, rocks and terrain
Read alongside organic-characters.md or nature-environments.md when simple blockout tools cannot match the reference.

## Coherent shape before surface population
For a creature, constrain body masses, gesture, limb attachments, head landmarks and tail centerline from the source. Use connected cross-sections with varying width/height for controlled forms; sweep a transported frame for curling tails/horns. Sample curvature sufficiently and inspect the inner bend for collapse, self-intersections and sudden frame twists. A bevel/subdivision may erase pointed identity features; compare the silhouette after every smoothing step.
For sculpted anatomy, establish primary/secondary forms, then retopologize when deformation or predictable UVs requires it. Voxel remesh changes topology and can destroy UVs/weights/creases; perform it before those authoring stages or on a preserved copy. Stable base topology is required for a useful multires workflow. Context-sensitive sculpt brushes are not assumed reliable headlessly: verify on the installed version and use explicit data/deformation operations where possible.

## Scales, plates, feathers and cloth
Generate one shaped master and place it in a surface tangent frame. Check normals, consistent orientation, overlap direction, protrusion and spacing at joints. Ray projection/shrinkwrap must hit the intended surface, not the opposite side or nearby limb. Bound projection distance and inspect undercuts.
Use geometry only where silhouette or parallax warrants it; bake normals/roughness for micro-scales. Build a continuous wing membrane with matching boundary loops and thickness appropriate to the style; inspect gaps to ribs from behind. Cloth needs coherent folds directed by support, tension and compression, not uniform sinusoidal noise.
For game-ready detail: preserve high source, create low mesh, UV it, cage/ray-distance test the bake, check seams and tangent normals, then inspect deformed poses if rigged.

## Plants
Record species/style-specific leaf silhouettes, branching order, crown envelope, trunk lean, cluster density and empty spaces from the image. Constrain seeded scattering to this envelope and exclusion masks; uniform spherical foliage is not an exact crown.
Choose cards, meshes or curves based on camera distance; inspect double-sided lighting, leaf thickness/transmission, alpha shadows and runtime support. Vary instances within the reference palette, not arbitrary hue noise. Check branch junctions and leaf attachment. Keep close-up hero leaves separate from distant population budgets.

## Rocks and ground
Reconstruct broad mass, strata, planes and erosion directions first; medium fracture next, micro detail last. Uniform noise at every frequency destroys deliberate rock planes. Preserve silhouette-important cracks as geometry; bake fine pores/grains.
For terrain, record elevation anchors/contours, slope breaks, waterways and the gameplay scale. Use broad height fields/meshes with those constraints before erosion/noise. Height fields cannot represent true caves or overhangs: use dedicated meshes/volumes where present. Geometry Nodes/instances scatter surface cover using slope, height and exclusion masks with deterministic seeds.
Check chunk borders, collision, traversability and actual gameplay-camera readability; a close-up texture does not prove landscape-scale match.

## Route changes
If controlled topology cannot recover complex organic volume, use a sculpt/retopo route or test a licensed image-to-3D base followed by manual/procedural cleanup. Such generators are optional, hardware/service dependent and do not guarantee hidden-side correctness or deformation topology. Record provenance and compare the same source/views before adopting the route.
