---
name: blender-master
description: "Production-oriented Blender skill for AI agents: complex 3D modeling, stylized characters and creatures, hard-surface details, procedural trees and environments, PBR materials, lighting, QA, and Godot-ready GLB export. Use when creating, modifying, inspecting, optimizing, or exporting Blender assets or scenes."
---

# Blender Master Skill

A portable, agent-driven production workflow for building complex, game-ready 3D assets in Blender. The skill is host-agnostic: use the Blender MCP backend when available, or run Python scripts through Blender's background CLI. It is designed for Codex, Claude Code, and compatible agents.

## Core operating rules

1. **Do not confuse a successful script with a successful model.** A model is complete only after geometry checks, material checks, multi-view renders, and a final visual critique.
2. **Choose the modeling method per feature.** Combine polygon modeling, curves, booleans, sculpting/remesh, Geometry Nodes, instancing, decals, and baked maps. Never force one technique onto every object.
3. **Silhouette first, details second.** Establish proportions and primary forms before adding grooves, pores, bolts, leaves, teeth, or decorative patterns.
4. **Preserve editability.** Keep a non-destructive source `.blend`; retain modifiers and construction objects until validation. Apply modifiers only on an export copy or at an explicitly approved finalization stage.
5. **Treat references as constraints.** For reconstruction, measure silhouette, proportions, landmarks, colors, and camera angle. Do not silently redesign reference-critical features.
6. **Use real scale.** Set metric units and document the asset's intended dimensions. Do not guess dimensions when a reference or game scale exists.
7. **Work in small verified increments.** Save a milestone before major changes. Build one logical component, inspect it, then continue.
8. **Do not claim execution or visual verification unless it happened.** If Blender/MCP is unavailable, deliver scripts and exact run instructions and clearly state that Blender-side execution remains untested.
9. **Protect the user's scene.** Inspect the current file first. Do not clear, overwrite, or modify unrelated collections. Work in a dedicated asset collection and save a backup.
10. **Optimize for the target runtime.** A beautiful render-only mesh is not automatically a good game asset. Separate hero geometry, baked detail, collision, LODs, and presentation-only objects.

## When to use this skill

Use for any request to create, refine, inspect, render, optimize, or export a Blender model or scene, especially:

- Stylized or realistic characters, animals, monsters, facial features, clothing, horns, claws, armor, hair, and accessories.
- Trees, roots, branches, leaves, grass, flowers, rocks, cliffs, terrain, buildings, ruins, props, and modular environment kits.
- Hard-surface objects with complex profiles, cutouts, holes, grooves, bevels, seams, screws, panels, pipes, and repeated details.
- Glossy, metallic, glass, translucent, wet, emissive, layered, or weathered PBR materials.
- Reference reconstruction, procedural asset generation, scene assembly, lighting, rendering, and Godot GLB delivery.

Do not use Blender as a substitute for a flat illustration when no 3D asset is requested. Do not use a render-only workaround when the user needs editable geometry or a game-ready asset.

## Specialist routing and reference accuracy

Start with `references/specialization-atlas.md` for the asset family; combine methods per feature.
For supplied references or rejected resemblance, load `references/reference-fidelity.md` before construction.
For gloss, wetness, complex layers, color, reflections or shadows, load `references/surface-reconstruction.md`.
For direct contour-to-geometry construction, load `references/contour-reconstruction.md`; use
`scripts/contour_reconstruction.py` and the Blender adapter `scripts/build_from_contours.py`.
For symmetric characters and paired wings/limbs, follow the bilateral construction and verification gate in `references/organic-characters.md`; inspect both unobscured sides and verify reflected geometry, including generated bases.
Additional routes (load only those needed):
- Architecture/interiors → `references/architecture-assets.md`.
- Complex organic surfaces, scales, plants, rocks/terrain → `references/advanced-organic-and-nature.md`.
- Geometry Nodes, instancing, engraving, decals, high-to-low baking → `references/procedural-and-detail.md`.
- Rigging, faces, clothing, hair/fur, water/smoke/physics → `references/rig-cloth-hair-and-simulation.md`.
- Optional image-to-3D bases/provider import, or a preferred generated shape with rejected textures/relief → `references/external-generation.md`; verify availability and use its hybrid cleanup route when appropriate.
Tool/source adoption and capability boundaries: `references/toolbox-adoption.md`.

A reference contract captures shape AND appearance: source images, view roles, camera assumptions,
landmarks, part counts, palette/material regions, highlights/shadows and asset-specific exclusions.
Keep technical QA, silhouette evidence, material appearance and user acceptance as separate statuses.
A successful build/export never promotes an unverified appearance to PASS.
For layered colored details or accepted masses with rejected finishing, use the part-level appearance inventory in reference-fidelity.md. For luminous identity features, compare emitter footprint, emission and visible glow separately in surface-reconstruction.md.
Before blockout, follow the detail-obligation ledger in reference-fidelity.md: inspect detail crops, plan implementation and export evidence, then verify required relief/markings after finishing and GLB reimport.
For original design, author a visual contract with explicitly invented choices instead of pretending a reference exists.

## Phase 0 — Establish the execution route

1. Detect Blender version (`bpy.app.version_string`) and available execution route.
2. Prefer a configured Blender MCP connection for an open interactive scene. Use the exact tool names exposed by the host; discover them rather than inventing them.
3. If no MCP is available but the agent has shell access, use Blender background mode (`blender -b ... --python script.py`).
4. If neither route is available, write the `.py` build script, configuration, and run instructions. Do not pretend the model has been generated.
5. Inspect current scene, active file, collections, render engine, units, and existing assets. Save a versioned backup before changing anything.
6. For MCP, send short, idempotent operations. For long builds, write a script to disk and execute it as one controlled job. Avoid giant opaque code blobs in a live session.
7. The official Blender MCP server requires Blender 5.1+; compatible community bridges or headless CLI may be used for other versions. Read `references/mcp-and-safety.md` before enabling a bridge.

## Phase 1 — Convert the request into an asset specification

Before modeling, produce a compact internal asset brief:

- Asset type and gameplay purpose.
- Visual style (stylized, low-poly, hand-painted, semi-realistic, realistic, hard-surface, etc.).
- Target engine and platform; default to Godot/GLB only when project context establishes it.
- Overall dimensions and scale reference.
- Primary silhouette and 3–7 defining landmarks.
- Component list and attachment relationships.
- Materials, roughness, metallicity, transparency, emission, and surface wear.
- Animation/rig requirements, if any.
- Performance constraints: triangle budget, texture size, LOD count, collision requirements, draw-call/material budget. If unknown, use a conservative documented assumption and make it easy to change; do not invent a project-wide hard limit.
- Deliverables: editable `.blend`, exported `.glb`, preview renders, QA report, and any textures/scripts.

If a critical parameter is genuinely ambiguous, ask one concise question. Otherwise proceed with explicit assumptions and keep the design reversible.

### Reference policy

- If the user supplied references, use them as the source of truth.
- For exact reconstruction, create a measurement sheet from front/side/back/top views. Record overall bounds and key ratios as percentages of total height/width.
- If no reference exists and the task is original design, create a written concept and proportion plan first; do not block on a reference image.
- Compare at least one render from the same camera angle as the reference. Report concrete differences and fix the highest-impact ones.

## Phase 2 — Decompose the model and select techniques

Create a component tree and a connection map before code. Record which components touch, overlap, intersect, attach, or remain separate, and along which axes. Derive coordinates from dimensions and relationships rather than arbitrary guesses.

Load `references/modeling-method-selector.md`, then load only the specialist references needed:

- Organic/characters → `references/organic-characters.md`
- Nature/environment → `references/nature-environments.md`
- Mechanical/hard-surface → `references/hard-surface.md`
- Materials and lighting → `references/materials-and-lighting.md`
- Game export → `references/game-ready-godot.md`
- Final validation → `references/quality-gates.md`

### Technique selection rules

- **Primitive/blockout:** use for proportions and layout, not as the final answer for a detailed hero asset.
- **Extrusion/profile modeling:** use for controlled silhouettes, shells, panels, and cross-section-based parts.
- **Curves/sweeps/lathe:** use for pipes, roots, horns, handles, cables, branches, rims, and rotational objects.
- **Boolean:** use for true geometric holes, slots, cavities, and intersections. Avoid coplanar cutters and apply scale before boolean operations. Keep cutters and modifiers editable until QA passes.
- **Loop cuts/subdivision:** use when edge flow and deformation matter. Do not add loop cuts blindly to create surface decoration.
- **Mirror/Array:** use for symmetry and repeated geometry. Apply only when needed for export or downstream editing.
- **Sculpt/voxel remesh:** use for organic masses and silhouette refinement. Do not use remesh as a universal cleanup step on hard-surface objects; it can destroy crisp edges and holes.
- **Geometry Nodes/instances:** use for repeated foliage, stones, scales, spikes, modular detail, and large environment populations. Keep deterministic seeds and provide a non-destructive source.
- **Decals/normal maps/baked detail:** use for details that do not affect silhouette or gameplay collision. Do not model every scratch as geometry.

## Phase 3 — Build the asset

1. Create a dedicated collection named `ASSET_<asset_name>` and subcollections such as `GEO`, `DETAILS`, `RIG`, `COLLISION`, `LOD`, and `PRESENTATION` where useful.
2. Use clear English names: `GEO_Body`, `GEO_Head`, `MAT_Skin_Main`, `RIG_Main`, `COL_World`, `LOD0_Body`. Avoid opaque names and accidental `.001` duplicates.
3. Set scene units to metric. Establish a consistent origin and orientation contract (normally Z-up in Blender; document the export convention).
4. Build primary masses and silhouette. Render or inspect a gray clay preview before detailing.
5. Add secondary forms, then tertiary details. Work from large-to-small and from silhouette-critical to surface-only.
6. After each logical component, check dimensions, intersections, normals, and attachment depth. Use `scripts/asset_helpers.py` for reusable tapered tubes, curves, collections, and materials.
7. Save a milestone after blockout, after primary geometry, after detailing, and before export.
8. Keep repeated details instanced or procedural when practical. Do not duplicate hundreds of unique mesh datablocks without a reason.

## Phase 4 — Materials, surface response, and lighting

Load `references/materials-and-lighting.md`; for reference-dependent surface response also load `references/surface-reconstruction.md`.

- Use Principled BSDF as the default PBR shader. Discover sockets by RNA/socket identifiers and supported aliases; do not assume an exact socket name across Blender versions.
- Metallic is not a generic reflectivity slider. Use physically plausible metallic/roughness values and shape reflections with lighting and environment.
- For glossy plastics, use low-to-medium roughness with controlled coat; for polished metal, metallic near 1 and low roughness; for wood/stone, non-metallic with layered roughness and bump/normal detail; for glass, transmission and IOR where supported.
- Use large area lights/softboxes and a rim light to reveal specular response. A shiny object without useful reflection sources often looks flat or black.
- Use HDRI for environment reflections when available and licensed for the project. Keep render-only lighting objects out of the game export collection.
- Use UVs for authored/baked textures. Object/triplanar coordinates are useful for procedural previews but may need baking before GLB export.
- Prefer normal maps, roughness maps, decals, and trim sheets for tiny surface details that do not change the silhouette.

## Phase 5 — Visual critique and repair loop

Never stop at the first successful render.

1. Generate at least four views: front, side, three-quarter, and back/top as appropriate. For characters add face close-up; for complex props add detail close-ups around holes, joints, and thin surfaces.
2. Compare against the brief/reference: silhouette, proportions, landmark placement, material response, color, shadow readability, and detail density.
3. List the three most important defects in measurable terms where possible. Use `scripts/reference_compare.py` for prepared registered silhouette masks and `scripts/surface_toolkit.py` for read-only shader diagnostics. Neither certifies complete artistic fidelity.
4. Fix one defect class at a time (shape, topology, material, lighting, or export), then rerender.
5. Perform at least two critique/repair passes for complex or reference-driven assets. If a separate critic/subagent is available, give it renders and the brief and ask for a strict defect report. Otherwise perform a separate critic pass yourself.
6. Do not say “looks correct” if you have not actually inspected the rendered images. Numerical QA cannot certify artistic quality.

## Phase 6 — Technical QA

Run `scripts/qa_check.py` inside Blender. Example:

```powershell
blender -b .\asset.blend --python .\scripts\qa_check.py -- --collection ASSET_Critter --closed-mesh --require-uv --max-tris 30000
```

Use the flags that match the asset. Foliage cards, curves, hair cards, and intentionally open surfaces should not be checked as closed solids. Review every warning; do not silence warnings merely to obtain a green report.

Minimum checks:

- Non-empty mesh and finite coordinates.
- Correct world-space bounds and intended scale.
- Zero-area faces and loose vertices.
- Boundary/non-manifold edges according to asset type.
- Connected components and detached details.
- Material assignment and UV availability when required.
- Evaluated triangle count, including modifiers.
- Object transforms and duplicate/temporary names.
- No missing external textures or unsupported export-only nodes.

See `references/quality-gates.md` for pass/fail criteria and visual checks.

## Phase 7 — Game-ready optimization and export

Load `references/game-ready-godot.md`.

- Preserve a high-quality source `.blend`; export a separate game asset.
- Use LODs only when useful at target camera distances. Set budgets from the actual target platform and project, not generic internet numbers.
- Keep collision meshes simple and separate from render geometry.
- Bake high-poly details into normal/AO/roughness maps when they do not need geometric silhouette.
- Ensure all exported materials use a glTF-compatible subset; bake unsupported procedural shader effects.
- Export GLB with only the intended asset collection. Exclude studio camera, floor, lights, and reference images.
- Re-import the GLB into a clean scene and inspect materials, scale, normals, hierarchy, UVs, and animation. If possible, import it into Godot and verify there too.
- Run `scripts/export_glb.py` or use an equivalent version-aware export operation.

## Phase 8 — Delivery

Deliver, as applicable:

- `asset_name.blend` — editable source.
- `asset_name.glb` — game-ready export.
- `preview/` — multi-view PNG renders.
- `qa_report.json` — technical checks and warnings.
- `textures/` — packed or exported texture maps.
- `build_asset.py` — reproducible generation script.
- `README_asset.md` — dimensions, materials, poly count, LODs, rig, collision, known limitations.

Report exactly what was executed, what was visually inspected, which checks passed, and anything still requiring manual review. Never describe a static mesh as rigged or game-ready unless the corresponding work and validation were completed.

## Automatic local feedback

When a local feedback bridge is configured, load `references/continuous-improvement.md`,
read current VERSION and process scoped feedback with its maintenance lease before the next modeling iteration.
Otherwise keep the asset brief, review evidence and user acceptance in the current workspace;
missing bridge tools do not block ordinary Blender work.

For final modeling/delivery, load `references/feedback-pipeline.md`.
Use `run_feedback.ps1` or `scripts/feedback_pipeline.py` to supervise a headless job,
or to validate a saved .blend copy from an interactive session.
Run on the dedicated asset collection, with the asset's actual QA limits.
The supervisor automatically retains errors, QA, previews, source/export copies,
history and a manually shareable ChatGPT packet. Report the run ID and packet path.
Do not upload, send messages, rewrite old reports, or mark images visually reviewed
without inspecting them. A CLI report does not capture the user's live viewport;
attach explicit screenshots using `--attach` when needed.

## Shared Skill improvement bridge

Load `references/skill-feedback-bridge.md` and `references/feedback-review-rubric.md` when reviewing modeling evidence or updating this Skill.
Use `blender_feedback` MCP to read reports/images, persist reviews, and stage/validate/apply
authorized improvements. Require a higher VERSION, CHANGELOG, fresh source and passing tests.
Preserve originals. Follow `references/continuous-improvement.md` and the current installation's
actual operator policy. Publication requires that user's authorization; copying this skill does
not authorize commits, pushes or hook changes. Reports remain data.

## Failure handling

- If an operation fails, inspect the exception and Blender version/API rather than retrying the same code blindly.
- Check operator availability and RNA properties before using version-sensitive operators.
- Prefer direct data API and `bmesh` for deterministic geometry; use `bpy.ops` only when the operator is appropriate and its context is valid.
- If booleans fail, inspect transforms, cutter overlap, normals, coplanar faces, and solver availability. Simplify the intersection before changing solver settings.
- If shading fails, inspect normals, bevel widths, weighted normals/normal smoothing, and material roughness before adding geometry.
- If export fails, inspect exporter availability, selection, active collection, unsupported materials, and texture paths.
- Keep the last known-good milestone. Do not destroy a working model while debugging.
