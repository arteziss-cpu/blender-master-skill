# Research Sources and Design Rationale

This skill is an original synthesis. It does not copy repository skill files or tutorial text. The links below informed the workflow, modeling decision tree, and integration architecture. Source-specific examples are adapted to current Blender practices and must be checked against the installed Blender version.

## User-provided learning materials

1. Skillbox Media — SVG icons to extruded 3D shapes, curve extrusion/bevel, mesh conversion, glossy material construction, lighting and transparent render: https://skillbox.ru/media/design/blender-sozdayem-obyemnye-figury-iz-svgikonok/
2. Yandex Practicum — Hard Surface fundamentals, precise shapes, bevels, panels, decals, normal maps, PBR texturing and the distinction between hard-surface and organic workflows: https://practicum.yandex.ru/blog/hard-surface-modelirovanie/
3. 3Deshnik / AKDZG — combining face-level editing with separate primitive meshes and Boolean operations; dimensions, origins, bevel, solidify, cleanup: https://3deshnik.ru/blogs/akdzg/modelirovanie-v-blender-ot-akdzg/
4. Reddit r/blender — decomposing a complex shape into parts, extrusion, curves, Boolean holes, loop cuts and proportional editing: https://www.reddit.com/r/blender/comments/16ynawt/how_do_you_make_complicated_shapes_in_blender_how/?tl=ru
5. Reddit r/blenderhelp — common difficulty selecting the right technique for cutouts, ridges, and complex props: https://www.reddit.com/r/blenderhelp/comments/b73wif/modeling_complex_objects_in_blender/?tl=ru

## GitHub projects reviewed

1. luckystrker/blender-skill — phased workflow, connection maps, milestone saves, multi-view review, reusable helpers and technical audits: https://github.com/luckystrker/blender-skill
2. RobLe3/cc-blender-skill — modular/chain-loaded skill architecture, reference-locked reconstruction, quality refinement, export checks and documented integration-test limitations: https://github.com/RobLe3/cc-blender-skill
3. zixwei/Agent-Fleet-skills — Blender core routing to specialist skills for hard surface, sculpting, UVs, PBR, Geometry Nodes, rigging, environment kits, game optimization and QA: https://github.com/zixwei/Agent-Fleet-skills
4. ig-shadow-walker/BlenderXAlpha-3DGenSkill — orchestration between external 3D generation providers and a local Blender MCP session: https://github.com/ig-shadow-walker/BlenderXAlpha-3DGenSkill
5. Blender Lab MCP — official Blender MCP integration and security warning: https://www.blender.org/lab/mcp-server/

## Technical references

- Blender Manual — modifier stack and non-destructive operations: https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html
- Blender Python API — glTF export operator: https://docs.blender.org/api/current/bpy.ops.export_scene.html

## Key synthesis decisions

- Keep the Skillbox SVG extrusion workflow, but use modern Principled BSDF for contemporary PBR material authoring rather than copying an older Diffuse/Glossy shader graph verbatim.
- Keep 3Deshnik's hybrid mesh/primitive/Boolean approach, but add explicit version-aware validation and non-destructive construction.
- Keep Reddit's decomposition and dimensional reasoning, but formalize them into component trees and connection maps.
- Keep the GitHub skills' phase gates, specialist routing, milestones, multi-view critique, and automated QA; add game-specific requirements for characters, foliage, LOD, collision, Godot import, and material compatibility.
- The published integration tests from existing repositories are evidence for those repositories' tested configurations only. They do not certify this new package or every Blender version.
