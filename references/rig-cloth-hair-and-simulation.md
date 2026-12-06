# Deformation, clothes, grooming and simulation
Load only the relevant section. These are execution guides, not a claim that automatic rigging or simulation has already been run.

## Rigging and faces
Establish pose/animation requirements before final topology. Place joints by anatomy/mechanism, maintain correct rest transforms and preserve a source without destructively applying the rig. Test shoulder/hip/elbow/knee or mechanical pivot extremes, including scale and skin weights.
Use explicit export bones, vertex groups and action ranges. Keep IK/control mechanisms separate from the runtime skeleton; bake animation where the format requires it.
For facial work use reference landmarks and expression tests; verify eyelids/lips do not intersect and silhouette changes remain intentional. A sphere eye plus a mouth curve does not establish production facial topology.
Do not label a static mesh rigged. Verify actual deformation and re-import animation.

## Clothes and layered armor
Derive panels from the supported body with intentional clearance and thickness. Preserve seams, openings and fold direction from the reference. Tension folds originate from supports and constraints; compression folds collect where material bunches.
For cloth simulation verify scale, pin groups, collision thickness, solver time and frame range. Cache a deterministic test before styling a final pose. Inspect clipping against the body and other layers throughout the delivery poses. Bake a static/game representation when a full simulation is not supported.

## Hair, fur and feathers
Design guide flow and silhouette first, then clump/length/density variation. Keep roots attached, avoid fur crossing thin membranes and preserve facial readability. Curves, mesh locks, hair cards and instanced feathers are different output representations; choose by renderer and game budget.
Check root contact, tip silhouette, specular flow, alpha sorting and shadows from multiple views. A Blender curve groom is not automatically exportable as GLB hair; create/test the chosen runtime representation.
For glossy strands use directional shading only when supported by the intended renderer/exporter.

## Water, smoke, fire, particles and destruction
Choose simulation for time-varying physical behavior; a mesh/volume/shader may be enough for a controlled static reference. Define units, domain extent, resolution, forces, collision, seed, time step and cache location.
Run a low-resolution test and inspect boundaries/collision before an expensive bake. Preserve caches and settings outside source-control text history when large; record paths/hashes and whether the full frame range was actually baked.
For games plan flipbooks, meshes, shaders, particle systems or baked animation explicitly. A Cycles volume or fluid simulation is not inherently a portable GLB effect.
