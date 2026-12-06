# Asset specialization atlas
Use for every new asset to select only the methods it needs. Categories combine: a dragon can require organic surfaces, scales, membranes, glossy layers, rigging and runtime export. This atlas covers common production families; an unfamiliar object is decomposed by its observed geometric/material behavior rather than silently reduced to primitives.

| Family | Construction decisions | Required discriminating views/checks | Load |
|---|---|---|---|
| Humans, faces, creatures, animals | Proportions/anatomy, coherent volumes, expression landmarks, deforming topology | Silhouette, face/limb close-ups, joints and deformation if rigged | organic-characters.md; advanced-organic-and-nature.md |
| Houses, interiors, cities, ruins | Structural sections, profiles, actual openings, modules, repeated trim | Facades, roof joins, interior light leaks, scale and snapping | architecture-assets.md; hard-surface.md |
| Vehicles, robots, machines, weapons | Dimensioned assemblies, functional pivots, profiles/booleans/bevels, clearances | Orthographic sheets, wheelbase/axles or moving-part clearances, highlight continuity | hard-surface.md; procedural-and-detail.md |
| Furniture, products, tools, jewelry | Manufacturable sections, wall thickness, turned/swept forms, edge radii | Underside, joins, thickness and material close-up | hard-surface.md; surface-reconstruction.md |
| Trees, flowers, grass, fungi | Branch hierarchy, leaf/petal geometry, crown constraints, controlled instances | Crown mask, trunk/branch joins, backlit leaves and alpha sorting | nature-environments.md; advanced-organic-and-nature.md |
| Rocks, cliffs, terrain, planets | Primary geology/contours before noise; heightfield versus overhang mesh | Sections, slope/scale, chunk seams, gameplay camera | advanced-organic-and-nature.md |
| Clothes, leather, armor, shoes | Pattern/panels, thickness, support/tension folds, articulated layers | Fit in target pose, seams, clipping, movement | rig-cloth-hair-and-simulation.md |
| Hair, fur, feathers | Guide flow, density, clumps, cards/curves at target distance | Silhouette, roots, grazing/back light, runtime representation | rig-cloth-hair-and-simulation.md |
| Water, smoke, fire, destruction | Simulation or controllable mesh/volume/shader depending on output | Baked playback range, collision, cache portability, runtime alternative | rig-cloth-hair-and-simulation.md |
| Logos, reliefs, ornaments, engravings | Exact contours, shallow extrusion, decals/bakes where sufficient | Outline, depth, contact and readability at delivery resolution | procedural-and-detail.md |
| Food, fabric, transparent/translucent objects | Coherent shape plus scale-aware subsurface, roughness or transmission | Thickness, backlight, reflection and neutral color | surface-reconstruction.md |
| Stylized/NPR, low-poly, miniatures | Shape language, deliberate planes, controlled normals, authored palette | Matched framing and game-distance readability | modeling-method-selector.md; surface-reconstruction.md |
| Scene/set dressing and large populations | Scale/origins, reusable prototypes, distribution constraints, visibility budget | Contacts, overlaps, composition, actual camera and evaluated counts | procedural-and-detail.md; architecture-assets.md |

## Vehicles and mechanical assemblies
Trace major side/front profiles first. For wheeled vehicles fix wheelbase, track width, wheel diameter, axle height and body overhangs before panels. Separate tires, glass, lights, paint, metal and interior. Subdivision-ready surfaces need deliberate support loops and reflective strip-light checks; bevels alone do not repair wavy panels.
Create moving assemblies around explicit pivots/axes, measure clearance through the motion range and preserve construction parts. For armor/robots verify silhouette and joint overlaps without assuming a generic humanoid proportion. Fictional reference shapes still override familiar engineering defaults unless the task requires functional realism.

## Style and unknown families
Identify whether the reference is a product photo, stylized painting, orthographic sheet or physically impossible composite. Preserve style-specific edge sharpness, feature exaggeration and shading logic. Do not “make realistic” a stylized design without a request.
For unknown objects: describe silhouette, surface continuity, thickness/openings, repetition, deformation and optical behavior; select methods from those properties, create a small hardest-feature test, then commit to the full construction route. Mark undocumented tools/features untested.
