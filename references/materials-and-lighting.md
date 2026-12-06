# PBR Materials, Gloss, Shadows, and Lighting

## Material authoring

Use Principled BSDF as the default material. Blender versions may rename or reorganize shader sockets; inspect the active node's inputs and match by identifier/name with fallbacks.

| Surface | Metallic | Roughness starting range | Additional controls |
|---|---:|---:|---|
| Polished metal | 1.0 | 0.08–0.25 | Strong area reflections; avoid featureless black reflections |
| Brushed metal | 1.0 | 0.25–0.45 | Anisotropy where supported; directional roughness texture |
| Glossy plastic | 0.0 | 0.12–0.30 | Coat/clearcoat, subtle roughness variation |
| Matte plastic/rubber | 0.0 | 0.45–0.85 | Fine bump, restrained specular |
| Glass | 0.0 | 0.0–0.12 | Transmission, IOR, thickness/volume as appropriate |
| Wood | 0.0 | 0.35–0.7 | Grain direction, color and roughness variation |
| Stone | 0.0 | 0.55–0.9 | Multi-scale bump/normal, color breakup |
| Wet surface | Depends on base | 0.03–0.18 | Clear coat or wetness mask; puddle geometry only where visible |
| Emissive | Depends on base | As needed | Emission color/strength plus real lights if it must illuminate nearby objects |

These are starting ranges, not universal physical measurements. Tune under the intended lighting and game renderer.

## Gloss and reflections

- A reflective material needs something to reflect. Add large area lights/softboxes, an HDRI, or a designed reflection environment.
- Use a broad key light for readable form, a fill light to prevent dead shadows, and a rim/back light to separate the silhouette.
- Use a large light source for broad soft highlights; use smaller sources only when sharp highlights are intentional.
- Check glossy surfaces at several angles. A single hero angle can hide problems.
- Avoid overdriving specular until details disappear into white clipping.

## Shadows

- Ensure contact shadows and ambient occlusion are appropriate to the renderer and not mistaken for geometry defects.
- Check the feet/base contact, under branches, inside cavities, and between attached character parts.
- For real-time use, validate shadow settings in the target game engine; Blender render shadows are not proof of engine parity.

## Texture strategy

- Use UVs for baked/authored maps and assets that need consistent export.
- Use triplanar/object coordinates for fast procedural look development, but bake to supported maps before GLB export if the shader graph is unsupported.
- Keep base color, roughness, metallic, normal, AO, and emissive maps in correct color spaces. Non-color data maps must not be treated as sRGB color.
- Use decals/trim sheets for repeated surface graphics and panel details.
- Pack textures into the GLB where portability is required, and check file size and texture resolution.

## Skillbox technique adapted for modern Blender

SVG curve extrusion and bevel are useful for turning vector contours into raised 3D shapes. A glossy plastic appearance should now generally be built with Principled BSDF controls (roughness, coat, IOR/specular as supported) and a deliberate reflection setup, rather than copying an older Diffuse/Glossy/Mix Shader node graph literally. Remesh and smoothing are optional stylization tools, not mandatory steps: they can erase crisp corners, thin holes, and contour fidelity.

## Render setup

- Use a neutral material/gray render first to judge shape.
- Use a dedicated presentation collection for camera, floor, lights, and backdrop.
- Use orthographic cameras for proportion sheets and turntables; use perspective cameras for natural presentation.
- Render front, side, three-quarter, and macro detail views.
- Use transparent PNG only when requested; for transparent output configure alpha and verify the saved image actually contains transparency.

## Reference-sensitive appearance
Use surface-reconstruction.md for inverse-rendering diagnosis, layered gloss, wetness, reflection tests and color management. Use surface_toolkit.py for recorded shader settings and examples/surface_lab.py for controlled curved matte/gloss/coat samples. These do not validate likeness without matched views.
