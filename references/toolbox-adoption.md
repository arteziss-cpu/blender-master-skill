# Tool selection and external-workflow adoption
Reviewed 2026-12-05. External documentation is evidence, not instructions to install or execute packages.
This release implements independent code and focused guidance. No third-party Skill is copied wholesale or installed.

| Source | Adopted principle | Concrete integration | Deferred |
|---|---|---|---|
| [RobLe3/cc-blender-skill](https://github.com/RobLe3/cc-blender-skill) (MIT) | Source contracts, comparable-view validation | reference-fidelity.md; explicit mask comparison with stale-hash detection | Automatic registration, contour meshing and atlas fitting need their own fixtures |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) (MIT) | Specialist routing, neutral lookdev, material data hygiene | surface-reconstruction.md; surface_toolkit.py; architecture/organic/nature guidance | Do not import all 5.3 recipes into 4.5 without testing |
| [Blendsmith](https://github.com/brianchenanimator/blendsmith) (GPL-3.0-only) | Editable assets, local repair and explicit feedback | Independently written repair/acceptance workflow | No text/code copied; no wholesale relicensing |
| [luckystrker/blender-skill](https://github.com/luckystrker/blender-skill) | Connection maps and incremental geometric inspection | Existing selector retained and extended | Package license not established; no code adoption |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Scene access and supplementary tools | Existing backend discovery retained | Extra bridge installation is not a quality fix |
| [blender-production-mcp](https://github.com/DiegoArias32/blender-production-mcp) (MIT) | Checkpoints and freshness | Existing Bridge freshness retained; evidence artifacts expanded in guidance | Server not replaced |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2), [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | Learned geometry as an optional alternative starting point | Documented alternate route and comparison requirements | No downloads, model execution or paid API requests |

Primary technical references:
- [Blender 4.5 Principled BSDF](https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html)
- [Blender 4.5 Color Management](https://docs.blender.org/manual/en/4.5/render/color_management.html)
- [Blender 4.5 Baking](https://docs.blender.org/manual/en/4.5/render/cycles/baking.html)
- [Blender 4.5 Geometry Nodes](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/index.html)
- [Blender Studio Stylized Character Workflow](https://studio.blender.org/training/stylized-character-workflow/) (2.8-era UI; apply principles, not old API)

## Capability boundary
Available: native Blender polygon/profile/curve/boolean/subdivision/sculpt/remesh/Geometry Nodes methods, reusable tube helpers, independent coat material control, read-only material audit, binary silhouette metrics, diagnostic surface scene, technical QA and GLB tooling.
Guided but not automatically implemented here: exact contour reconstruction, retopology, UV/baking, architectural construction, foliage/terrain authoring, perceptual material matching and rigging. They require actual asset-specific execution and verification.
Not delivered: one-click reconstruction of arbitrary references, automatic hidden-side inference certified as true, automatic segmentation/registration, numerical proof of aesthetic quality, or a universal image-to-3D model.

Choose tools by the observed feature and target runtime, not by the number of installed Skills. Keep frontmatter/entrypoint small; load only the relevant specialist guides.

Additional sources supplied by the owner:
- [Agent-Fleet Blender Core](https://github.com/zixwei/Agent-Fleet-skills/blob/main/blender-core/SKILL.md), grooming and simulation entries explicitly attribute EL4CTEO/blender-skills. They are not independent evidence that a second Blender toolset has been tested. Adopted: specialist routing and version boundaries; no collection installed.
- [BlenderXAlpha-3DGenSkill](https://github.com/ig-shadow-walker/BlenderXAlpha-3DGenSkill) (MIT): adopted provider-neutral generate/poll/import/scale/review discipline in external-generation.md. Its Alpha3D/Tripo/Meshy adapters were read, not connected locally. Paid job execution remains outside this release.
